"""Redfin scraper API: DataGuru Python SDK example.

Runs DataGuru's Redfin APIs and prints the JSON they return:
  - Redfin Apartments Search: $0.0012 per successful request ($1.20 per 1,000)
  - Redfin Property Search: $0.0012 per successful request ($1.20 per 1,000)
  - Redfin Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py redfin-apartments
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def redfin_apartments(dg):
    """Redfin Apartments Search: Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans."""
    return dg.call(
        "redfin-apartments",
        target="Austin",
    )


def redfin_search(dg):
    """Redfin Property Search: Search homes for sale or rent on Redfin with prices, beds, baths, and property photos."""
    return dg.call(
        "redfin-search",
        query="Austin",
    )


def redfin_property_details(dg):
    """Redfin Property Details. Finds a URL with Redfin Property Search first (both calls are billed)."""
    results = redfin_search(dg)
    url = first_url(results, r"https://www\.redfin\.com/[A-Z]{2}/[\w%./?=&~-]+/home/\d+")
    return dg.call("redfin-property-details", property_url=url)


EXAMPLES = {
    "redfin-apartments": redfin_apartments,
    "redfin-search": redfin_search,
    "redfin-property-details": redfin_property_details,
}
DEFAULT = ['redfin-apartments', 'redfin-search', 'redfin-property-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
