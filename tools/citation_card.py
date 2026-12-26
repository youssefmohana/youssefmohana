"""Draw assets/citations.svg from OpenAlex. Run: python tools/citation_card.py

New paper? Add its DOI to DOIS. Papers are looked up by DOI because OpenAlex
keeps this author under more than one author record.
"""
import datetime
import html
import json
import pathlib
import re
import time
import urllib.request

DOIS = ("10.3390/math12213438", "10.21608/auej.2026.501974")
ROOT = pathlib.Path(__file__).resolve().parent.parent
CARD = ROOT / "assets" / "citations.svg"
README = ROOT / "readme.md"
API = "https://api.openalex.org/works/doi:{}?select=doi,cited_by_count,counts_by_year"
TRIES = 4
MAX_YEARS = 4
BAR_HEIGHT = 102
BLUE = "#7fb0ff"


def fetch(doi):
    for attempt in range(1, TRIES + 1):
        try:
            with urllib.request.urlopen(API.format(doi), timeout=20) as reply:
                return json.load(reply)
        except OSError:
            if attempt == TRIES:
                raise
            time.sleep(5 * attempt)


def metrics(works, this_year):
    """Totals over all papers. Raises on odd data, so a bad reply never reaches the card."""
    counts = [work["cited_by_count"] for work in works]
    if not counts or any(type(count) is not int or count < 0 for count in counts):
        raise ValueError(f"unexpected citation counts: {counts}")
    ranked = sorted(counts, reverse=True)
    by_year = {}
    for work in works:
        for row in work["counts_by_year"]:
            year = int(row["year"])
            by_year[year] = by_year.get(year, 0) + int(row["cited_by_count"])
    first = max(min(by_year, default=this_year), this_year - MAX_YEARS + 1)
    return {
        "citations": sum(counts),
        "h_index": sum(count >= rank for rank, count in enumerate(ranked, 1)),
        "papers": len(counts),
        "years": [(year, by_year.get(year, 0)) for year in range(first, this_year + 1)],
    }


def describe(data, day):
    years = ", ".join(f"{count} in {year}" for year, count in data["years"])
    return (f"OpenAlex, as of {day}: citations {data['citations']}, h-index {data['h_index']}, "
            f"journal papers {data['papers']}. Citations by year: {years}.")


def render(data, day):
    body = ""
    totals = ((data["citations"], "citations"), (data["h_index"], "h-index"), (data["papers"], "journal papers"))
    for i, (number, label) in enumerate(totals):
        x = 56 + i * 215
        body += (f'<text class="u" style="animation-delay:{i * .15:.2f}s" x="{x}" y="160" font-size="86" '
                 f'font-weight="700" fill="{BLUE}">{number}</text>'
                 f'<text x="{x + 2}" y="204" font-size="25" fill="#d5e0ea">{label}</text>\n')
    top = max(count for _, count in data["years"]) or 1
    left = 1144 - len(data["years"]) * 96
    for i, (year, count) in enumerate(data["years"]):
        x, height = left + i * 96, round(count / top * BAR_HEIGHT)
        body += (f'<rect class="b" style="animation-delay:{.3 + i * .2:.2f}s" x="{x + 12}" y="{200 - height}" '
                 f'width="72" height="{height}" rx="5" fill="{BLUE}"/>'
                 f'<text x="{x + 48}" y="{190 - height}" font-size="24" font-weight="700" text-anchor="middle" fill="#fff">{count}</text>'
                 f'<text x="{x + 48}" y="226" font-size="20" text-anchor="middle" fill="#a9b9c9">{year}</text>\n')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 248" role="img" aria-labelledby="t d">
<title id="t">Citation metrics from OpenAlex</title><desc id="d">{html.escape(describe(data, day))}</desc>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#142544"/></linearGradient></defs>
<style>
text{{font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif}}
.b{{transform-box:fill-box;transform-origin:bottom;animation:b 1.1s cubic-bezier(.2,.8,.2,1) backwards}}@keyframes b{{from{{transform:scaleY(0)}}}}
.u{{animation:u .7s ease-out backwards}}@keyframes u{{from{{opacity:0;transform:translateY(14px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="1" y="1" width="1198" height="246" rx="16" fill="url(#bg)" stroke="{BLUE}" stroke-opacity=".45" stroke-width="2"/>
<text x="56" y="58" font-size="26" font-weight="700" fill="#f4f8fb">OpenAlex <tspan dx="10" font-size="20" font-weight="400" fill="#a9b9c9">as of {day}</tspan></text>
<text x="{left - 14}" y="58" font-size="22" text-anchor="end" fill="#d5e0ea">Citations by year</text>
{body}</svg>
'''


def with_alt(readme, text):
    """Keep the picture's description in the README in step with the card."""
    new, found = re.subn(r'(<img src="assets/citations\.svg" alt=")[^"]*', lambda m: m[1] + html.escape(text), readme)
    if found != 1:
        raise ValueError(f"expected one citations.svg image in the README, found {found}")
    return new


def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    day = f"{today.day} {today:%B %Y}"
    data = metrics([fetch(doi) for doi in DOIS], today.year)
    card, readme = render(data, day), with_alt(README.read_text(encoding="utf-8"), describe(data, day))
    CARD.write_text(card, encoding="utf-8", newline="\n")
    README.write_text(readme, encoding="utf-8", newline="\n")
    print(describe(data, day))


if __name__ == "__main__":
    main()
