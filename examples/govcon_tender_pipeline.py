"""Zero-dependency GovCon tender pipeline for SAM.gov and EU/Norway TED v3.

export APIFY_TOKEN="apify_api_..."
python examples/govcon_tender_pipeline.py
"""

import json
import os
import urllib.request

API_BASE = "https://api.apify.com/v2/acts"


def run_actor_sync(actor_slug: str, payload: dict, token: str) -> list[dict]:
    req = urllib.request.Request(
        f"{API_BASE}/{actor_slug}/run-sync-get-dataset-items",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = os.environ["APIFY_TOKEN"]

    sam_bids = run_actor_sync(
        "vimplement~sam-gov-federal-contracts-api",
        {
            "queries": ["software", "cybersecurity"],
            "naicsCodes": ["541511"],
            "noticeTypes": ["o", "k", "p", "r"],
            "includeContactDetails": True,
            "onlyNew": True,
            "maxResults": 25,
        },
        token,
    )
    ted_bids = run_actor_sync(
        "vimplement~eu-ted-public-procurement-tenders-api",
        {
            "countries": ["NOR", "SWE", "DNK"],
            "cpvCodes": ["72000000"],
            "noticeTypes": ["cn-standard", "pin-only"],
            "daysBack": 30,
            "activeOnly": True,
            "onlyNew": True,
            "maxResults": 25,
        },
        token,
    )

    normalized = [
        {
            "source": "SAM.gov",
            "title": b.get("title", ""),
            "buyer": b.get("agency") or b.get("department") or "",
            "deadline": b.get("responseDeadline", ""),
            "contact": b.get("contactEmail", ""),
            "url": b.get("samUrl") or b.get("url") or "",
        }
        for b in sam_bids
    ] + [
        {
            "source": "EU TED",
            "title": t.get("title") or t.get("noticeTitle") or "",
            "buyer": t.get("buyerName", ""),
            "deadline": t.get("deadline") or t.get("submissionDeadline") or "",
            "contact": (t.get("buyerEmails") or [""])[0] if isinstance(t.get("buyerEmails"), list) else t.get("buyerEmail", ""),
            "url": t.get("tedUrl") or t.get("url") or "",
        }
        for t in ted_bids
    ]

    print(json.dumps({"sam_count": len(sam_bids), "ted_count": len(ted_bids), "tenders": normalized}, indent=2))


if __name__ == "__main__":
    main()
