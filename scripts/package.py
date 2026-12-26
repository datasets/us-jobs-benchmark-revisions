"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "us-jobs-benchmark-revisions",
    "title": "US Payroll Jobs Benchmark Revisions since 1979",
    "description": "The March 2025 benchmark cut 861,000 jobs from the US payroll count, the biggest downward revision since 2009, after 598,000 the year before. How far the monthly jobs report's estimate of total nonfarm employment was off each March once tax records came in, every year since 1979, with the preliminary figure since 2000, from the US Bureau of Labor Statistics. Updated annually.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "BLS benchmark revision", "jobs report revision", "payroll employment benchmark", "nonfarm payrolls revised",
        "CES benchmark revisions by year", "jobs revision 2025 861,000", "preliminary benchmark revision", "QCEW benchmark",
        "US employment overstated", "monthly jobs report accuracy", "BLS jobs data revisions", "total nonfarm employment",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: a work of the US Bureau of Labor Statistics (17 U.S.C. 105); BLS asks for credit",
                  "path": "https://www.bls.gov/opub/copyright-information.htm"}],
    "sources": [
        {"title": "US Bureau of Labor Statistics, CES Technical Note, Table 5: CES total nonfarm preliminary and final benchmark revisions",
         "path": "https://www.bls.gov/web/empsit/cestn.htm"},
        {"title": "BLS, CES benchmark article", "path": "https://www.bls.gov/web/empsit/cesbmart.htm"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"benchmark-revisions": {"key": "year", "dateField": "year", "maxKeyLoss": 0, "minRows": 47}}}},
    "resources": [{
        "path": "data/benchmark-revisions.csv", "name": "benchmark-revisions",
        "title": "Total nonfarm benchmark revisions, March of each year since 1979", "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("year", "integer", "Benchmark year: the revision applies to the March employment level of that year."),
            F("final_revision_thousands", "integer", "Final benchmark revision: benchmark level minus the published estimate for March, thousands of jobs (negative means the survey overcounted)."),
            F("final_revision_pct", "number", "Final revision as a percent of employment; blank where BLS shows under 0.05% (see the next column)."),
            F("final_pct_under_0_05", "boolean", "True where BLS shows the percent revision as under 0.05% in absolute value."),
            F("preliminary_revision_thousands", "integer", "Preliminary benchmark revision, announced in August or September of the benchmark year, thousands (from 2000)."),
            F("preliminary_revision_pct", "number", "Preliminary revision, percent; blank where under 0.05% or not available."),
            F("preliminary_pct_under_0_05", "boolean", "True where the preliminary percent is under 0.05%; blank before 2000."),
            F("final_minus_preliminary_thousands", "integer", "Final minus preliminary revision, thousands (BLS's Difference column in thousands, recomputed)."),
            F("note", "string", "Short version of BLS's footnote for that year (series reconstructions and scope changes)."),
        ], "primaryKey": ["year"]},
    }],
    "views": [{
        "name": "final-revisions",
        "title": "The 2025 benchmark cut 861,000 jobs from the US payroll count, the biggest cut since 2009",
        "description": "Final benchmark revision to US total nonfarm employment each March, thousands of jobs, 1979 to 2025. Below zero means the monthly survey had counted too many jobs. The cut was 902,000 in 2009, 598,000 in 2024 and 861,000 in 2025.",
        "resourceName": "benchmark-revisions",
        "specType": "plot",
        "spec": {
            "height": 360, "marginLeft": 55,
            "x": {"tickFormat": "d", "label": None, "domain": [1978, 2030]},
            "y": {"grid": True, "label": "Revision (thousands of jobs)", "domain": [-1000, 800]},
            "marks": [
                {"type": "ruleY", "staticData": [{"y": 0}], "y": "y", "stroke": "#6b7280"},
                {"type": "ruleX", "x": "year", "y1": 0, "y2": "final_revision_thousands", "stroke": "#111827"},
                {"type": "dot", "x": "year", "y": "final_revision_thousands", "fill": "#111827", "r": 3},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
