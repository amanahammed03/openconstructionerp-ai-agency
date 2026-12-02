"""Chief of Staff audit.

Reads the daily JSON reports written by each employee, verifies the work,
and returns one ledger row per agent plus a summary for the boss.

Run on its own to see today's audit:
    python automation/chief_audit.py [--date YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config" / "agents.json"
VALID_STATUSES = {"COMPLETED", "IN_PROGRESS", "BLOCKED", "FAILED"}
REQUIRED_FIELDS = ("timestamp", "agent", "task", "status")


@dataclass
class AuditRow:
    report_date: str
    timestamp: str
    agent_id: str
    agent: str
    task: str
    status: str          # COMPLETED / IN_PROGRESS / BLOCKED / FAILED / MISSING
    artifact: str
    summary: str
    chief_note: str      # why the Chief accepted / downgraded the record

    def sheet_row(self) -> list[str]:
        """The four columns required by the assignment."""
        return [self.timestamp, self.agent, self.task, self.status]


def load_config(path: Path = CONFIG_PATH) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _now(cfg: dict) -> datetime:
    return datetime.now(ZoneInfo(cfg.get("timezone", "UTC")))


def _check_artifact(artifact: str, report_day: date, cfg: dict, base: Path) -> str | None:
    """Return a problem description, or None if the artifact is good."""
    if not artifact:
        return "no artifact path given"
    p = Path(artifact)
    if not p.is_absolute():
        p = base / p
    if not p.is_file():
        return f"artifact not found: {artifact}"
    size = p.stat().st_size
    if size < cfg.get("min_artifact_bytes", 200):
        return f"artifact too small ({size} bytes)"
    tz = ZoneInfo(cfg.get("timezone", "UTC"))
    modified = datetime.fromtimestamp(p.stat().st_mtime, tz).date()
    if modified != report_day:
        return f"artifact is from {modified}, not {report_day}"
    return None


def audit_employee(emp: dict, report_day: date, reports_dir: Path, cfg: dict, base: Path) -> AuditRow:
    day = report_day.isoformat()
    record_path = reports_dir / day / f"{emp['id']}.json"
    now = _now(cfg).isoformat(timespec="seconds")

    if not record_path.is_file():
        return AuditRow(day, now, emp["id"], emp["name"], emp["task"], "MISSING", "",
                        "", "No report received from this employee today")

    try:
        rec = json.loads(record_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        return AuditRow(day, now, emp["id"], emp["name"], emp["task"], "FAILED", "",
                        "", f"Report file is not valid JSON: {e}")

    missing = [k for k in REQUIRED_FIELDS if not rec.get(k)]
    if missing:
        return AuditRow(day, now, emp["id"], emp["name"], emp["task"], "FAILED",
                        rec.get("artifact", ""), rec.get("summary", ""),
                        f"Report missing fields: {', '.join(missing)}")

    status = str(rec["status"]).upper().strip()
    ts = str(rec["timestamp"])
    task = rec.get("task") or emp["task"]
    artifact = rec.get("artifact", "")
    summary = rec.get("summary", "")
    note = "Verified"

    if status not in VALID_STATUSES:
        return AuditRow(day, ts, emp["id"], emp["name"], task, "FAILED", artifact, summary,
                        f"Unknown status '{rec['status']}'")

    try:
        rec_day = datetime.fromisoformat(ts).date()
    except ValueError:
        return AuditRow(day, ts, emp["id"], emp["name"], task, "FAILED", artifact, summary,
                        f"Bad timestamp '{ts}'")
    if rec_day != report_day:
        return AuditRow(day, ts, emp["id"], emp["name"], task, "FAILED", artifact, summary,
                        f"Report is dated {rec_day}, not {report_day}")

    if status == "COMPLETED":
        problem = _check_artifact(artifact, report_day, cfg, base)
        if problem:
            status, note = "FAILED", f"Claimed COMPLETED but {problem}"
    elif status in ("BLOCKED", "FAILED"):
        note = "Employee reported a problem"
    else:
        note = "Work still in progress"

    return AuditRow(day, ts, emp["id"], emp["name"], task, status, artifact, summary, note)


def run_audit(report_day: date | None = None, reports_dir: Path | None = None,
              cfg: dict | None = None, base: Path = ROOT) -> dict:
    cfg = cfg or load_config()
    report_day = report_day or _now(cfg).date()
    reports_dir = reports_dir or (base / cfg.get("reports_dir", "reports"))

    rows = [audit_employee(e, report_day, reports_dir, cfg, base) for e in cfg["employees"]]

    counts: dict[str, int] = {}
    for r in rows:
        counts[r.status] = counts.get(r.status, 0) + 1
    workers = len(rows)
    completed = counts.get("COMPLETED", 0)

    chief = cfg["chief"]
    chief_row = AuditRow(
        report_date=report_day.isoformat(),
        timestamp=_now(cfg).isoformat(timespec="seconds"),
        agent_id=chief["id"], agent=chief["name"], task=chief["task"],
        status="COMPLETED",
        artifact=f"{cfg.get('reports_dir', 'reports')}/{report_day.isoformat()}/chief-audit.json",
        summary=f"Audited {workers} employees: {completed} completed",
        chief_note="Audit finished",
    )
    all_rows = rows + [chief_row]

    return {
        "company": cfg["company"],
        "report_date": report_day.isoformat(),
        "generated_at": chief_row.timestamp,
        "workers": workers,
        "agents_logged": len(all_rows),
        "counts": counts,
        "completion_rate": round(100 * completed / workers, 1) if workers else 0.0,
        "rows": [asdict(r) for r in all_rows],
    }


def build_brief(audit: dict, sheet_url: str = "", dashboard_url: str = "") -> str:
    """Plain-text daily brief the Chief sends to the boss."""
    order = ["COMPLETED", "IN_PROGRESS", "BLOCKED", "FAILED", "MISSING"]
    counts = audit["counts"]
    lines = [
        f"{audit['company']} - Daily brief for {audit['report_date']}",
        "=" * 60,
        f"Employees audited: {audit['workers']}   |   Completion rate: {audit['completion_rate']}%",
        "Status: " + "  ".join(f"{s}={counts.get(s, 0)}" for s in order),
        "",
        "WHAT EACH EMPLOYEE DID TODAY",
    ]
    for r in audit["rows"]:
        if r["agent_id"] == "chief-of-staff":
            continue
        lines.append(f"- [{r['status']}] {r['agent']}: {r['task']}")
        if r["summary"]:
            lines.append(f"    Result: {r['summary']}")
        if r["status"] != "COMPLETED":
            lines.append(f"    Chief note: {r['chief_note']}")
        if r["artifact"]:
            lines.append(f"    File: {r['artifact']}")

    attention = [r for r in audit["rows"] if r["status"] in ("BLOCKED", "FAILED", "MISSING")]
    lines += ["", "NEEDS YOUR ATTENTION"]
    lines += [f"- {r['agent']}: {r['chief_note']}" for r in attention] or ["- Nothing. All employees delivered."]

    if sheet_url or dashboard_url:
        lines.append("")
    if sheet_url:
        lines.append(f"Ledger (Google Sheet): {sheet_url}")
    if dashboard_url:
        lines.append(f"Dashboard: {dashboard_url}")
    lines += ["", "- Chief of Staff (automated report)"]
    return "\n".join(lines)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Run the Chief of Staff audit")
    ap.add_argument("--date", help="Report date YYYY-MM-DD (default: today)")
    ap.add_argument("--reports-dir", help="Folder with employee reports")
    a = ap.parse_args()
    d = date.fromisoformat(a.date) if a.date else None
    result = run_audit(d, Path(a.reports_dir).resolve() if a.reports_dir else None)
    print(build_brief(result))
