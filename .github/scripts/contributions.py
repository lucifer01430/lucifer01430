"""Build the profile card from GitHub's public year view, including shared private counts."""
import calendar
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
import sys


def render(html, year):
    heading = re.search(r'([\d,]+)\s+contributions?\s+in\s+' + str(year), html)
    if not heading:
        raise ValueError("Missing calendar heading")
    total = int(heading[1].replace(",", ""))
    months = [0] * 12
    for count, month in re.findall(r'>([\d,]+) contributions? on (\w+)', html):
        months[list(calendar.month_name).index(month) - 1] += int(count.replace(",", ""))
    if sum(months) != total:
        raise ValueError("Incomplete calendar, keeping the last verified card")

    # Scale the monthly plot to the busiest month, leaving room for value labels.
    points = [(325 + 43 * i, 155 - round(94 * count / max(1, max(months))))
              for i, count in enumerate(months)]
    line = " ".join(f"{x},{y}" for x, y in points)
    labels = []
    for i, (x, y) in enumerate(points):
        labels.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#2457ed" stroke="white" stroke-width="2"/>'
                      f'<text x="{x}" y="{y-11}" font-weight="bold">{months[i]}</text>'
                      f'<text x="{x}" y="183">{calendar.month_abbr[i+1]}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="208" viewBox="0 0 840 208">
<title>{total:,} contributions in {year}</title>
<defs><linearGradient id="area" x2="0" y2="1">
<stop stop-color="#6898ff" stop-opacity=".62"/><stop offset="1" stop-color="#eef4ff"/>
</linearGradient></defs>
<rect x="1" y="1" width="838" height="206" rx="16" fill="white" stroke="#cdddf9" stroke-width="2"/>
<g font-family="Arial,sans-serif" fill="#192c51">
<text x="30" y="52" font-size="20" font-weight="bold" fill="#204ed4">Contributions in {year}</text>
<text x="28" y="123" font-size="62" font-weight="bold">{total:,}</text>
<text x="30" y="165" font-size="18" fill="#465a80">@lucifer01430</text>
<path d="M282 28V180" stroke="#cdddf9"/>
<path d="M325 155 L{line} L798 155Z" fill="url(#area)"/>
<polyline points="{line}" fill="none" stroke="#2457ed" stroke-width="3" stroke-linejoin="round"/>
<g font-size="14" text-anchor="middle">{chr(10).join(labels)}</g>
</g></svg>
"""


if __name__ == "__main__":
    year = datetime.now(timezone.utc).year
    url = f"https://github.com/users/{sys.argv[1]}/contributions?from={year}-01-01&to={year}-12-31"
    html = subprocess.check_output(["curl", "-fsSL", "--retry", "3", "--max-time", "30", url], text=True)
    Path(sys.argv[2]).write_text(render(html, year))
