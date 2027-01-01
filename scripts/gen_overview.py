#!/usr/bin/env python3
"""Build the animated overview assets for the profile README.

Writes assets/snake.svg (contribution grid plus a snake that eats it),
assets/activity.svg (the plain contribution calendar) and assets/metrics.svg
(live counts). Standard library only, so the workflow
needs nothing installed. Data comes from the public GitHub contribution
calendar and the REST API.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

LOGIN = os.environ.get("GH_LOGIN", "Abdelrahman-Moataz")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
UA = "overview-assets (+https://github.com/%s)" % LOGIN

FONT = "ui-sans-serif, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def fetch(url, accept=None):
    headers = {"User-Agent": UA}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    if accept:
        headers["Accept"] = accept
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read().decode("utf-8", "replace")


def contributions():
    """Return (cells, total) where cells is [(column, row, level, count)]."""
    html = fetch("https://github.com/users/%s/contributions" % LOGIN)
    counts = {}
    for m in re.finditer(r'<tool-tip[^>]*for="contribution-day-component-(\d+)-(\d+)"[^>]*>([^<]*)</tool-tip>', html):
        row, col, text = int(m.group(1)), int(m.group(2)), m.group(3)
        n = 0
        if not text.startswith("No "):
            hit = re.match(r"\s*(\d+)", text)
            if hit:
                n = int(hit.group(1))
        counts[(col, row)] = n
    cells = []
    for m in re.finditer(r'<td[^>]*data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html):
        date, level = m.group(1), int(m.group(2))
        cells.append((date, level))
    if not cells:
        raise SystemExit("no contribution cells parsed")
    # pair dates with (column, row) by DOM order: rows are emitted first, so
    # the grid fills row by row; rebuild columns from the date.
    grid = {}
    for date, level in cells:
        d = datetime.strptime(date, "%Y-%m-%d")
        grid[date] = (level, d.weekday())
    # column index = weeks since the first Sunday in the calendar
    dates = sorted(grid)
    first = datetime.strptime(dates[0], "%Y-%m-%d")
    # first cell of the calendar is a Sunday
    out = []
    for date in dates:
        level, _ = grid[date]
        d = datetime.strptime(date, "%Y-%m-%d")
        col = (d - first).days // 7
        row = (d.weekday() + 1) % 7  # Monday=0 -> row 1, Sunday=6 -> row 0
        out.append((date, col, row, level, counts.get((col, row), 0)))
    total = sum(c[4] for c in out)
    return out, total


def repos():
    data = json.loads(fetch("https://api.github.com/users/%s/repos?per_page=100&sort=pushed" % LOGIN))
    return [r for r in data if not r.get("fork")]


def snake_svg(cells, total):
    """Contribution grid from 1 October 2026, with a gold snake crossing it."""
    from datetime import datetime as _dt, timedelta

    window_start = _dt(2026, 10, 1)
    first_sunday = window_start - timedelta(days=(window_start.weekday() + 1) % 7)
    kept = []
    for date, _c, _r, level, count in cells:
        d = _dt.strptime(date, "%Y-%m-%d")
        if d < first_sunday:
            continue
        col = (d - first_sunday).days // 7
        row = (d.weekday() + 1) % 7
        kept.append((col, row, level, count, d))
    if not kept:
        raise SystemExit("no cells inside the snake window")

    cell, gap = 34, 8
    step = cell + gap
    padx, pady, padtop = 26, 40, 26
    cols = max(c[0] for c in kept) + 1
    rows = 7
    width = padx * 2 + cols * step - gap
    height = padtop + pady + rows * step - gap
    lead = step
    total_len = lead + (cols - 1) * rows * step + (rows - 1) * step
    dur = 11.0

    greens = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
    rects = []
    for col, row, level, _n, _d in kept:
        x = padx + col * step
        y = padtop + row * step
        if level == 0:
            rects.append('<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s"/>'
                         % (x, y, cell, cell, greens[0]))
            continue
        dist = lead + col * rows * step + (row * step if col % 2 == 0 else (rows - 1 - row) * step)
        te = min(max(dist / total_len, 0.001), 0.985)
        te2 = min(te + 0.006, 0.996)
        rects.append(
            '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s">'
            '<animate attributeName="opacity" dur="%.1fs" repeatCount="indefinite" '
            'keyTimes="0;%.4f;%.4f;0.997;1" values="1;1;0;0;1"/></rect>'
            % (x, y, cell, cell, greens[level], dur, te, te2))

    # month labels above the columns
    labels = []
    for month in (10, 11, 12):
        d = _dt(2026, month, 1)
        col = (d - first_sunday).days // 7
        if 0 <= col < cols:
            labels.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="#5b7089">%s</text>'
                          % (padx + col * step, padtop - 12, FONT, d.strftime("%b")))

    # serpentine path the snake follows
    pts = [(padx - step, padtop + cell / 2.0)]
    for col in range(cols):
        x = padx + col * step + cell / 2.0
        pts.append((x, padtop + cell / 2.0))
        end_row = rows - 1 if col % 2 == 0 else 0
        pts.append((x, padtop + cell / 2.0 + end_row * step))
        if col < cols - 1:
            pts.append((padx + (col + 1) * step + cell / 2.0, padtop + cell / 2.0 + end_row * step))
    path = "M %.1f %.1f " % pts[0] + " ".join("L %.1f %.1f" % p for p in pts[1:])

    gold, gold_dark = "#ffb454", "#d98a2b"
    body = []
    segments = 30
    for i in range(segments):
        r = 12.8 - i * 0.36
        if r < 2.4:
            break
        colour = gold if (i // 2) % 2 == 0 else gold_dark
        body.append(
            '<circle r="%.1f" fill="%s" opacity="%.2f">'
            '<animateMotion dur="%.1fs" begin="%.3fs" repeatCount="indefinite" path="%s"/></circle>'
            % (r, colour, 0.98 - i * 0.012, dur, 0.019 * (i + 1), path))

    head = (
        '<g>'
        '<animateMotion dur="%.1fs" repeatCount="indefinite" rotate="auto" path="%s"/>'
        '<ellipse cx="1" cy="0" rx="15.5" ry="11.5" fill="%s"/>'
        '<ellipse cx="7" cy="0" rx="9" ry="7" fill="%s"/>'
        '<circle cx="6" cy="-4.8" r="3.2" fill="#fff6e2"/>'
        '<circle cx="6.6" cy="-4.8" r="1.7" fill="#1a1208"/>'
        '<circle cx="6" cy="4.8" r="3.2" fill="#fff6e2"/>'
        '<circle cx="6.6" cy="4.8" r="1.7" fill="#1a1208"/>'
        '<path d="M15 0 L23 0" stroke="#ff7a59" stroke-width="2.1" stroke-linecap="round" fill="none"/>'
        '<path d="M23 0 L31 -4.5 M23 0 L31 4.5" stroke="#ff7a59" stroke-width="1.8" stroke-linecap="round" fill="none">'
        '<animate attributeName="opacity" values="1;1;0.15;0.15;1" keyTimes="0;0.42;0.46;0.86;0.9" dur="1.6s" repeatCount="indefinite"/>'
        '</path>'
        '</g>' % (dur, path, gold_dark, gold))

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="A gold snake crossing my GitHub contribution grid from 1 October 2026 and eating the squares">'
        '<title>Contribution snake</title>'
        '<desc>A gold snake crosses my contribution grid for October to December 2026 and eats each square as it passes, then starts again.</desc>'
        '<rect width="%d" height="%d" rx="14" fill="#0d1117"/>'
        '%s%s'
        '<g font-family="%s">%s</g>'
        '%s</svg>'
        % (width, height, width, height, width, height, "".join(rects), "", MONO,
           "".join(labels), head + "".join(body)))


def metrics_svg(rep, total_contrib, cells):
    active = sum(1 for c in cells if c[3] > 0)
    langs = {}
    for r in rep:
        if r.get("language"):
            langs[r["language"]] = langs.get(r["language"], 0) + 1
    ordered = sorted(langs.items(), key=lambda kv: -kv[1])
    stars = sum(r.get("stargazers_count", 0) for r in rep)
    dart = langs.get("Dart", 0)
    today = datetime.now(timezone.utc).strftime("%-d %B %Y")

    colours = {"Dart": "#00b4ab", "JavaScript": "#f1e05a", "Python": "#3572A5", "C++": "#f34b7d",
               "HTML": "#e34c26", "CSS": "#563d7c", "TypeScript": "#3178c6",
               "Jupyter Notebook": "#DA5B0B", "SAS": "#B34936", "Java": "#b07219"}
    cards = [
        ("%d" % len(rep), "public repositories", "#42a5f5"),
        ("{:,}".format(total_contrib), "contributions in the last year", "#39d353"),
        ("%d" % stars, "stars across them", "#ffb454"),
        ("%d" % dart, "of them written in Dart", "#7c5cff"),
    ]
    width, height = 1200, 292
    bar_x, bar_w = 56, 1088
    total_repos = sum(n for _, n in ordered) or 1
    x = bar_x
    bars, legend = [], []
    lx = 56
    for name, n in ordered:
        bw = bar_w * n / total_repos
        col = colours.get(name, "#3a4a63")
        bars.append('<rect x="%.2f" y="214" width="%.2f" height="12" rx="3" fill="%s"/>' % (x, max(bw - 2, 2), col))
        legend.append('<circle cx="%d" cy="248" r="5" fill="%s"/><text x="%d" y="253" font-family="%s" '
                      'font-size="12.5" fill="#7d8fa9">%s %d</text>' % (lx + 5, col, lx + 16, FONT, name, n))
        x += bw
        lx += 118
    blocks = []
    bx = 56
    for val, label, col in cards:
        blocks.append('<text x="%d" y="120" font-family="%s" font-size="46" font-weight="700" fill="%s">%s</text>'
                      % (bx, FONT, col, val))
        blocks.append('<text x="%d" y="148" font-family="%s" font-size="14" fill="#93a4bd">%s</text>'
                      % (bx, FONT, label))
        bx += 272
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" '
        'aria-label="Snapshot on %s: %d public repositories, %s contributions in the last year, %d stars, %d Dart repositories">'
        '<defs><linearGradient id="card" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#111823"/></linearGradient></defs>'
        '<rect width="%d" height="%d" rx="14" fill="url(#card)" stroke="#21262d"/>'
        '<text x="56" y="44" font-family="%s" font-size="12.5" fill="#5b7089" letter-spacing="2">PUBLIC SNAPSHOT &#183; %s &#183; %d ACTIVE DAYS</text>'
        '<text x="1144" y="44" text-anchor="end" font-family="%s" font-size="12.5" fill="#3f5570">refreshed daily by GitHub Actions</text>'
        '<line x1="56" y1="62" x2="1144" y2="62" stroke="#1b2430"/>'
        '%s'
        '<text x="56" y="190" font-family="%s" font-size="12" fill="#5b7089" letter-spacing="1.5">PUBLIC REPOSITORIES BY PRIMARY LANGUAGE</text>'
        '%s%s</svg>'
        % (width, height, width, height, today, len(rep), "{:,}".format(total_contrib), stars, dart,
           width, height, MONO, today.upper(), active, MONO, "".join(blocks), MONO,
           "".join(bars), "".join(legend))
    )


def activity_svg(cells, total):
    """The real contribution calendar: one square per day, shaded by count."""
    from datetime import datetime as _dt

    if not cells:
        raise SystemExit("no contribution cells for the calendar")

    cols = max(c[1] for c in cells) + 1
    step, cell = 16, 12
    x0, y0 = 64, 96
    width, height = 1200, 292
    greens = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

    squares = []
    for date, col, row, level, count in cells:
        squares.append(
            '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s">'
            '<title>%s: %d contribution%s</title></rect>'
            % (x0 + col * step, y0 + row * step, cell, cell, greens[min(level, 4)],
               date, count, "" if count == 1 else "s"))

    months, seen = [], set()
    for date, col, row, level, count in sorted(cells):
        d = _dt.strptime(date, "%Y-%m-%d")
        if d.day <= 7 and d.month not in seen:
            seen.add(d.month)
            months.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="#5b7089">%s</text>'
                          % (x0 + col * step, y0 - 12, FONT, d.strftime("%b")))

    weekdays = []
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        weekdays.append('<text x="%d" y="%d" text-anchor="end" font-family="%s" font-size="11.5" '
                        'fill="#5b7089">%s</text>'
                        % (x0 - 10, y0 + row * step + cell - 1, FONT, name))

    active = sorted(_dt.strptime(c[0], "%Y-%m-%d") for c in cells if c[4] > 0)
    streak = longest = 0
    prev = None
    for d in active:
        streak = streak + 1 if prev is not None and (d - prev).days == 1 else 1
        longest = max(longest, streak)
        prev = d
    best = max(cells, key=lambda c: c[4])
    stats = [
        ("{:,}".format(sum(c[4] for c in cells)), "contributions"),
        ("%d" % len(active), "active days"),
        ("%d" % longest, "longest streak"),
        ("%d" % best[4], "best day, " + _dt.strptime(best[0], "%Y-%m-%d").strftime("%-d %b")),
    ]
    blocks = []
    for i, (val, label) in enumerate(stats):
        bx, by = 944 + (i % 2) * 116, 118 + (i // 2) * 64
        blocks.append('<text x="%d" y="%d" font-family="%s" font-size="27" font-weight="700" '
                      'fill="#e6edf3">%s</text>' % (bx, by, FONT, val))
        blocks.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="#7d8fa9">%s</text>'
                      % (bx, by + 18, FONT, label))

    legend = ['<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="#5b7089">Less</text>'
              % (x0, y0 + 7 * step + 14, FONT)]
    lx = x0 + 38
    for shade in greens:
        legend.append('<rect x="%d" y="%d" width="12" height="12" rx="3" fill="%s"/>'
                      % (lx, y0 + 7 * step + 4, shade))
        lx += 17
    legend.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="#5b7089">More</text>'
                  % (lx + 4, y0 + 7 * step + 14, FONT))

    first = min(c[0] for c in cells)
    last = max(c[0] for c in cells)
    span = "%s \u2013 %s" % (_dt.strptime(first, "%Y-%m-%d").strftime("%-d %b %Y"),
                              _dt.strptime(last, "%Y-%m-%d").strftime("%-d %b %Y"))

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="Contribution calendar from %s: %s contributions on %d active days">'
        '<title>Contribution calendar</title>'
        '<desc>One square per day for the last year. The darker the square, the more contributions landed that day.</desc>'
        '<rect width="%d" height="%d" rx="14" fill="#0d1117"/>'
        '<text x="64" y="44" font-family="%s" font-size="12.5" fill="#5b7089" letter-spacing="2">'
        'CONTRIBUTION CALENDAR</text>'
        '<text x="1144" y="44" text-anchor="end" font-family="%s" font-size="12.5" fill="#3f5570">%s</text>'
        '<line x1="64" y1="62" x2="1144" y2="62" stroke="#1b2430"/>'
        '<g font-family="%s">%s%s</g>'
        '%s%s%s'
        '<text x="64" y="262" font-family="%s" font-size="12" fill="#5b7089">'
        'Every square is one day. The darker the square, the more contributions landed that day.</text>'
        '</svg>'
        % (width, height, width, height, first, "{:,}".format(sum(c[4] for c in cells)), len(active),
           width, height, MONO, MONO, span, FONT, "".join(squares), "".join(months) + "".join(weekdays),
           "".join(blocks), "", "".join(legend), FONT))


def main():
    cells, total = contributions()
    rep = repos()
    os.makedirs("assets", exist_ok=True)
    with open("assets/snake.svg", "w", encoding="utf-8") as f:
        f.write(snake_svg(cells, total))
    with open("assets/activity.svg", "w", encoding="utf-8") as f:
        f.write(activity_svg(cells, total))
    with open("assets/metrics.svg", "w", encoding="utf-8") as f:
        f.write(metrics_svg(rep, total, cells))
    print("snake.svg, activity.svg and metrics.svg written: %d cells, %s contributions, %d repos"
          % (len(cells), "{:,}".format(total), len(rep)))


if __name__ == "__main__":
    main()
