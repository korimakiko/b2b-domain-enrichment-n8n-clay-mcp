#!/usr/bin/env python3
"""
Zero-dependency Python quickstart for LeadPulse B2B Domain Enricher.
Usage:
  export APIFY_API_TOKEN="apify_api_..."
  python enrich_domains.py cal.com allbirds.com linear.app
"""
import csv
import json
import os
import sys
import urllib.request

ENDPOINT = (
    "https://api.apify.com/v2/acts/leadpulse-labs~leadpulse-b2b-enricher/"
    "run-sync-get-dataset-items?format=json&clean=true"
)


def enrich_domains(domains: list[str], token: str) -> list[dict]:
    payload = json.dumps({
        "domains": domains,
        "maxPagesPerDomain": 3,
        "includeDnsIntel": True,
        "includeBuyingSignals": True,
    }).encode("utf-8")

    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        sys.exit("Set APIFY_API_TOKEN environment variable first (free $5/mo at https://apify.com).")

    domains = sys.argv[1:] or ["cal.com", "allbirds.com", "linear.app"]
    print(f"Enriching {len(domains)} domains via LeadPulse B2B...")
    leads = enrich_domains(domains, token)

    out_csv = "enriched-leads.csv"
    fields = [
        "domain", "companyName", "businessArchetype", "leadTier", "leadScore",
        "bestEmail", "bestEmailConfidence", "emailProvider", "dmarcPolicy",
        "technologies", "suggestedIcebreaker",
    ]
    with open(out_csv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for item in leads:
            row = {k: item.get(k, "") for k in fields}
            if isinstance(row["technologies"], list):
                row["technologies"] = ", ".join(row["technologies"])
            writer.writerow(row)

    print(f"Saved {len(leads)} enriched leads to {out_csv}")


if __name__ == "__main__":
    main()
