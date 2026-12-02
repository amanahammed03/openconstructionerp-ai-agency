"""TEST ONLY: create sample employee reports in test-data/ so you can try the
Chief's pipeline before the real AI employees are running.

This never writes to the real reports/ folder, and runs using it are labelled
[TEST] in the email subject. Do not present test data as real agent output.

    python automation/make_test_reports.py                      # all 7 complete
    python automation/make_test_reports.py --missing sales      # simulate an absent employee
    python automation/make_test_reports.py --blocked seo-aeo    # simulate a blocked employee
    python automation/make_test_reports.py --fake-complete web-dev   # claims COMPLETED, no file
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chief_audit import ROOT, load_config  # noqa: E402

TEST = ROOT / "test-data"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="YYYY-MM-DD (default today)")
    ap.add_argument("--missing", nargs="*", default=[])
    ap.add_argument("--blocked", nargs="*", default=[])
    ap.add_argument("--fake-complete", nargs="*", default=[])
    a = ap.parse_args()

    cfg = load_config()
    tz = ZoneInfo(cfg["timezone"])
    day = a.date or datetime.now(tz).date().isoformat()
    rdir = TEST / "reports" / day
    rdir.mkdir(parents=True, exist_ok=True)

    for i, emp in enumerate(cfg["employees"]):
        eid = emp["id"]
        rec_path = rdir / f"{eid}.json"
        if eid in a.missing:
            rec_path.unlink(missing_ok=True)
            print(f"  {eid}: no report (MISSING)")
            continue
        ts = datetime.fromisoformat(f"{day}T08:{10 + i * 5:02d}:00").replace(tzinfo=tz).isoformat()
        artifact = f"outputs/{eid}/{day}-output.md"
        status, summary = "COMPLETED", f"[TEST DATA] Sample output for: {emp['task']}"
        if eid in a.blocked:
            status, summary = "BLOCKED", "[TEST DATA] Source website did not load; retry tomorrow"
        if eid in a.fake_complete:
            (TEST / artifact).unlink(missing_ok=True)
        elif status == "COMPLETED":
            out = TEST / artifact
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(f"# TEST DATA - {emp['name']} - {day}\n\n"
                           f"Task: {emp['task']}\n\n" + ("Placeholder content for pipeline testing. " * 8),
                           encoding="utf-8")
            stamp = datetime.fromisoformat(ts).timestamp()
            os.utime(out, (stamp, stamp))  # file dated on the report day
        rec = {"timestamp": ts, "agent_id": eid, "agent": emp["name"], "task": emp["task"],
               "status": status, "artifact": artifact, "summary": summary,
               "next_action": "[TEST DATA]"}
        rec_path.write_text(json.dumps(rec, indent=2), encoding="utf-8")
        print(f"  {eid}: {status}")
    print(f"Test reports written to {rdir.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
