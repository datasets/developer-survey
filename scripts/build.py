"""Build tidy CSVs from the Stack Overflow Developer Survey 2026 published aggregates.

archive/{technology,ai,work,methodology}.json  from
    https://github.com/StackExchange/Survey/tree/main/packages/archive/2026/json
Writes:
  data/languages-over-time.csv, data/databases-over-time.csv, data/web-frameworks-over-time.csv
      share of respondents who did extensive work with each technology, by survey year
  data/results-2026.csv  every answer share in the four chapters, by question, respondent group and series

Run: python3 scripts/build.py
"""
import csv
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ["technology", "ai", "work", "methodology"]
SERIES = {"Languages_Timeseries": "languages-over-time.csv", "Databases_Timeseries": "databases-over-time.csv",
          "WebFramework_Timeseries": "web-frameworks-over-time.csv"}


def clean(q):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", q or ""))).strip()


def main():
    chapters = {c: json.loads((ROOT / "archive" / f"{c}.json").read_text()) for c in CHAPTERS}
    tech = chapters["technology"]
    for key, fname in SERIES.items():
        rows = sorted(((int(x["response"]), x["series"], f"{100 * x['pct']:.1f}") for x in tech[key]["data"] if x["pct"] is not None),
                      key=lambda r: (r[0], -float(r[2])))
        assert len(rows) > 100, (key, len(rows))
        with open(ROOT / "data" / fname, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["year", "technology", "share_pct"])
            w.writerows(rows)
    out = []
    for c in CHAPTERS:
        for qname, q in chapters[c].items():
            if qname in SERIES:
                continue
            slices = q["meta"]["slices"]
            for x in q["data"]:
                s = slices[x["slice"]]
                out.append([c, qname, clean(q["meta"]["question"]), s["slice_type"], s["slice_value"], s["n"],
                            x["series"] or "", x["response"], "" if x["count"] is None else x["count"],
                            "" if x["pct"] is None else f"{100 * x['pct']:.1f}",
                            x.get("median_yearly_salary_usd", ""), x.get("mean_prof_years", "")])
    assert len(out) > 3000, len(out)
    with open(ROOT / "data" / "results-2026.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["row", "chapter", "question_id", "question", "group_type", "group", "group_respondents", "series", "response", "count", "share_pct", "median_salary_usd", "mean_years_experience"])
        w.writerows([i, *r] for i, r in enumerate(out, 1))
    print(f"{len(out)} 2026 result rows; time series written")


if __name__ == "__main__":
    main()
