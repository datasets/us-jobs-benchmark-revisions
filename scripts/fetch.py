"""Download the BLS CES technical note page (cestn.htm) with Table 5, benchmark revisions, into archive/.
BLS refuses requests without a User-Agent that gives a contact.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://www.bls.gov/web/empsit/cestn.htm"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub.io data bot (data@datahub.io)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    if b"CES total nonfarm preliminary and final benchmark revisions" not in body:
        raise SystemExit("cestn.htm: Table 5 not found")
    (ROOT / "archive" / "cestn.htm").write_bytes(body)
    print("fetched cestn.htm")


if __name__ == "__main__":
    main()
