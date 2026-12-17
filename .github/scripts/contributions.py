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

    bars = []
    for i, value in enumerate(months):
        x = 30 + 30 * i
        height = max(3, round(54 * value / max(1, max(months))))
        color = "#e5edff" if not value else "#2457ed" if value == max(months) else "#80aaff"
        bars.append(f'<rect x="{x-9}" y="{158-height}" width="18" height="{height}" rx="3" fill="{color}"/>'
                    f'<text x="{x}" y="178" font-size="11" text-anchor="middle">{calendar.month_abbr[i+1]}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="201" viewBox="0 0 390 201">
<title>{total:,} contributions in {year}</title>
<rect x=".5" y=".5" width="389" height="200" rx="14" fill="white" stroke="#cdddf9"/>
<g font-family="Arial,sans-serif" fill="#192c51">
<text x="22" y="35" font-size="19" font-weight="bold" fill="#204ed4">GitHub contributions</text>
<rect x="307" y="14" width="61" height="29" rx="9" fill="#edf3ff"/>
<text x="337" y="34" font-size="16" font-weight="bold" fill="#204ed4" text-anchor="middle">{year}</text>
<text x="20" y="87" font-size="46" font-weight="bold">{total:,}</text>
{chr(10).join(bars)}
</g></svg>
"""


if __name__ == "__main__":
    year = datetime.now(timezone.utc).year
    url = f"https://github.com/users/{sys.argv[1]}/contributions?from={year}-01-01&to={year}-12-31"
    html = subprocess.check_output(["curl", "-fsSL", "--retry", "3", "--max-time", "30", url], text=True)
    Path(sys.argv[2]).write_text(render(html, year))
