"""Rebuild the profile trophies from public GitHub data. Python 3.10+, no packages."""
import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USER = "omkarrr2533"
BUS = f"{USER}/Complete-Bus-Tracking-System-Web-Application-"
MERGED = f"is:pr is:public is:merged author:{USER}"
EXTERNAL = f"{MERGED} -user:{USER}"
REVIEWS = f"is:pr is:public reviewed-by:{USER} -author:{USER}"


def github(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "om-profile"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request("https://api.github.com/" + path, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.load(response)
            if data.get("incomplete_results"):
                raise RuntimeError("GitHub returned an incomplete search.")
            return data
        except (OSError, RuntimeError, ValueError):
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def counts():
    def search(query):
        params = urllib.parse.urlencode({"q": query, "per_page": 1})
        return github("search/issues?" + params)["total_count"]

    return (search(MERGED), search(EXTERNAL), search(REVIEWS),
            github("repos/" + BUS)["stargazers_count"])


# Colours are decorative. All numbers are direct counts, with no invented ranks.
CUPS = (
    ("Merged PRs", "#ffdd8a", "#df8c26", "#fdecc6",
     '<path d="M-7 -8V0Q-7 7 0 7H6M6 -6V7"/><circle cx="-7" cy="-8" r="3"/><circle cx="6" cy="-7" r="3"/><circle cx="6" cy="7" r="3"/>'),
    ("External merges", "#68efd2", "#129b89", "#c1fff1",
     '<path d="M-8 -8V8M-8 2Q7 2 7 -7M1 -3 7 -9 12 -3"/><circle cx="-8" cy="-8" r="3"/><circle cx="-8" cy="8" r="3"/>'),
    ("PRs reviewed", "#c3b1ff", "#8861d5", "#e6dbff",
     '<path d="M-10 0 -3 7 10 -7" stroke-width="4.7"/>'),
    ("CityBus stars", "#ffac8c", "#db6847", "#ffe1cf",
     '<path d="M0 -12 3.5 -4 12 -3 5 3 7 11 0 7 -7 11 -5 3 -12 -3 -3.5 -4Z" fill="#0b2331" stroke-width="1.4"/>'),
)


def cup(index, number, columns):
    label, light, shade, shine, emblem = CUPS[index]
    x, y = (index % columns) * 250, (index // columns) * 202
    size = 40 if number < 10000 else 32
    return f"""  <g transform="translate({x} {y})">
    <defs>
      <linearGradient id="gold{index}" x1="0" y1="0" x2=".85" y2="1">
        <stop stop-color="{shine}"/><stop offset=".38" stop-color="{light}"/><stop offset="1" stop-color="{shade}"/>
      </linearGradient>
      <radialGradient id="glow{index}">
        <stop stop-color="{light}" stop-opacity=".15"/><stop offset="1" stop-color="{light}" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <rect x="5" y="5" width="240" height="192" rx="18" fill="#0c2131"/>
    <g transform="translate(125 55)">
      <circle cy="11" r="60" fill="url(#glow{index})"/>
      <g fill="{light}">
        <path d="M-56 -24l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM50 4l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>
        <circle cx="58" cy="-17" r="2"/><circle cx="-48" cy="12" r="1.8"/>
        <path opacity=".65" d="M-30 31Q-46 30-51 19Q-39 18-30 31M-24 38Q-39 43-45 33Q-33 30-24 38M30 31Q46 30 51 19Q39 18 30 31M24 38Q39 43 45 33Q33 30 24 38"/>
      </g>
      <path d="M-21 -21H-39Q-39 6-17 8 M21 -21H39Q39 6 17 8" stroke="{light}" fill="none" stroke-linejoin="round" stroke-width="5"/>
      <path d="M-5 12H5V24Q5 30 16 30V35H-16V30Q-5 30-5 24Z" fill="{shade}"/>
      <path d="M-27 -28H27C26 4 16 19 0 19S-26 4-27 -28Z" fill="url(#gold{index})"/>
      <rect x="-30" y="-31" width="60" height="6" rx="3" fill="{shine}"/>
      <path d="M-20 -20Q-19 -3-13 4" stroke="{shine}" opacity=".65" stroke-linecap="round" stroke-width="3" fill="none"/>
      <rect x="-18" y="30" width="36" height="5" rx="2" fill="{light}"/>
      <rect x="-23" y="36" width="46" height="7" rx="2.5" fill="{shade}"/>
      <g transform="translate(0 -6) scale(.84)" stroke="#0b2331" stroke-linecap="round" stroke-linejoin="round" stroke-width="3.3" fill="none">{emblem}</g>
    </g>
    <text x="125" y="142" fill="#f7fbff" font-weight="700" font-size="{size}">{number:,}</text>
    <text x="125" y="174" font-size="21" font-weight="600" fill="{light}">{label}</text>
  </g>"""


def render(values, columns):
    w, h = 250 * columns, 202 * (len(CUPS) // columns)
    desc = ", ".join(f"{spec[0]} {n}" for spec, n in zip(CUPS, values))
    parts = "\n".join(cup(i, n, columns) for i, n in enumerate(values))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="totals" font-family="Segoe UI,Arial,sans-serif" text-anchor="middle">
  <title id="totals">{desc}</title>
{parts}
</svg>
"""


def write(values, target=ROOT / "assets"):
    if len(values) != 4 or any(type(n) is not int or n < 0 for n in values):
        raise ValueError("Missing or invalid count. Keeping the last good snapshot.")
    if values[1] > values[0] or values[1] == 0:
        raise ValueError("Inconsistent merge counts. Keeping the last good snapshot.")
    for filename, columns in (("trophies.svg", 4), ("trophies-small.svg", 2)):
        (target / filename).write_text(render(values, columns), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write(counts())
