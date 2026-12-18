"""Build data/benchmark-revisions.csv from Table 5 of the BLS CES technical note (archive/cestn.htm).

Each March, BLS re-anchors the payroll survey (Current Employment Statistics) to near-complete counts from
unemployment-insurance tax records (QCEW). The revision is the benchmark level minus the published estimate for
March. "(2)" in the table means the absolute percent revision is under 0.05%: the percent is blank and
pct_under_0_05 is true. Footnote numbers on the year become a short note.

    python3 scripts/build.py
"""
import csv, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES = {
    "3": "SIC to NAICS conversion (support activities for animal production removed from scope); federal government levels re-derived from QCEW",
    "4": "Other federal government reconstructed for 2010 Census temporary workers (about 4,000 added)",
    "5": "13 industries added for noncovered employment (95,000 added to the benchmark level)",
    "6": "Several series reconstructed, including about 466,000 moved from private households into scope",
    "7": "Services for the elderly reconstructed (27,000 lower); revision against the originally published level was -199,000",
    "8": "Security guards series reconstructed (3,000 higher); revision against the originally published level was 138,000",
    "9": "Rail double count of 16,000 removed; revision against the originally published level was -505,000",
    "10": "Several series reconstructed, including an imputed level for services for the elderly (about 83,000 higher)",
    "11": "About 50,000 recoded from computer manufacturing to managing offices",
    "12": "About 83,200 taxi and limousine employment left out of the revision amount; central bank employment moved to commercial banking",
}


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def pct(cell):
    if cell == "(2)":
        return "", "true"
    return str(float(cell)), "false"


def main():
    text = (ROOT / "archive" / "cestn.htm").read_text(encoding="utf-8", errors="replace")
    table = next(t for t in re.findall(r"<table[^>]*>(.*?)</table>", text, re.S) if "Table 5." in t)
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
        cells = [clean(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
        m = re.fullmatch(r"(\d{4})(?:\((\d+)\))?", cells[0]) if cells else None
        if not m:
            continue
        final_pct, final_small = pct(cells[1])
        row = {"year": int(m[1]), "final_revision_thousands": int(cells[2]), "final_revision_pct": final_pct,
               "final_pct_under_0_05": final_small, "preliminary_revision_thousands": "", "preliminary_revision_pct": "",
               "preliminary_pct_under_0_05": "", "final_minus_preliminary_thousands": "", "note": NOTES.get(m[2] or "", "")}
        if len(cells) == 7:
            pp, ps = pct(cells[3])
            row.update({"preliminary_revision_pct": pp, "preliminary_pct_under_0_05": ps,
                        "preliminary_revision_thousands": int(cells[4]),
                        "final_minus_preliminary_thousands": int(cells[2]) - int(cells[4])})
        rows.append(row)
    years = [r["year"] for r in rows]
    assert years == list(range(1979, years[-1] + 1)), years
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "benchmark-revisions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "years", years[0], "to", years[-1])


if __name__ == "__main__":
    main()
