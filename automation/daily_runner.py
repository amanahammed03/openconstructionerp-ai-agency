"""Daily cycle run by the scheduler after the employees finish.

Chief audit -> local ledger (CSV + Excel) -> dashboard -> Google Sheet -> email.

    python automation/daily_runner.py              # real run for today
    python automation/daily_runner.py --dry-run    # no Google Sheet / email
    python automation/daily_runner.py --test       # use test-data/ (see make_test_reports.py)

Safe to run twice: rows are de-duplicated and each delivery step is
recorded in state/<date>.json so the email is not sent twice.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import traceback
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chief_audit import ROOT, load_config, run_audit, build_brief  # noqa: E402
from reporting import (to_row, append_local_ledger, write_excel, append_google_sheet,  # noqa: E402
                       build_html_email, send_email, env)
from dashboard import build_dashboard  # noqa: E402


def load_dotenv(path: Path) -> None:
    """Minimal .env loader so scheduled runs get the same settings."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


class Lock:
    def __init__(self, path: Path):
        self.path = path

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            sys.exit(f"Another run is in progress (delete {self.path} if it is stale).")
        os.write(self.fd, str(os.getpid()).encode())
        return self

    def __exit__(self, *exc):
        os.close(self.fd)
        self.path.unlink(missing_ok=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Run the daily Chief of Staff reporting cycle")
    ap.add_argument("--date", help="Report date YYYY-MM-DD (default: today)")
    ap.add_argument("--dry-run", action="store_true", help="Skip Google Sheet and email")
    ap.add_argument("--test", action="store_true", help="Use test-data/ instead of real reports")
    ap.add_argument("--resend-email", action="store_true", help="Send the email again even if already sent")
    a = ap.parse_args()

    load_dotenv(ROOT / ".env")
    cfg = load_config()
    base = ROOT / "test-data" if a.test else ROOT
    ledger_dir = base / "ledger"
    csv_path, xlsx_path = ledger_dir / "ledger.csv", ledger_dir / "ledger.xlsx"
    dash_path = base / "dashboard.html" if a.test else ROOT / "dashboard" / "index.html"
    report_day = date.fromisoformat(a.date) if a.date else None

    with Lock(base / "state" / "run.lock"):
        audit = run_audit(report_day, base / cfg.get("reports_dir", "reports"), cfg, base)
        day = audit["report_date"]
        state_path = base / "state" / f"{day}.json"
        state = json.loads(state_path.read_text()) if state_path.is_file() else {}

        def save_state():
            state_path.parent.mkdir(parents=True, exist_ok=True)
            state_path.write_text(json.dumps(state, indent=2))

        # 1. Chief's own audit record
        audit_file = base / cfg.get("reports_dir", "reports") / day / "chief-audit.json"
        audit_file.parent.mkdir(parents=True, exist_ok=True)
        audit_file.write_text(json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")

        rows = [to_row(r) for r in audit["rows"]]
        sheet_url = f"https://docs.google.com/spreadsheets/d/{env('SHEET_ID')}" if env("SHEET_ID") else ""
        dash_url = env("DASHBOARD_URL")

        # 2. Local ledger + Excel + dashboard (always)
        added = append_local_ledger(csv_path, rows)
        write_excel(csv_path, xlsx_path)
        build_dashboard(csv_path, dash_path, cfg["company"], audit["generated_at"], env("SHEET_CSV_URL"))
        print(f"[ok] Local ledger: {added} new rows -> {csv_path.relative_to(ROOT)}")
        print(f"[ok] Excel: {xlsx_path.relative_to(ROOT)}")
        print(f"[ok] Dashboard: {dash_path.relative_to(ROOT)}")

        brief = build_brief(audit, sheet_url, dash_url)
        print("\n" + brief + "\n")
        if a.dry_run:
            print("[skip] --dry-run: Google Sheet and email not touched")
            return 0

        failures = 0
        # 3. Google Sheet
        if state.get("sheet_done"):
            print("[skip] Google Sheet already updated for", day)
        elif not (env("SHEET_ID") and env("GOOGLE_APPLICATION_CREDENTIALS")):
            print("[warn] SHEET_ID / GOOGLE_APPLICATION_CREDENTIALS not set; Sheet skipped")
        else:
            try:
                n = append_google_sheet(rows, env("SHEET_ID"), env("GOOGLE_APPLICATION_CREDENTIALS"),
                                        env("SHEET_TAB", "Ledger"))
                state["sheet_done"] = True
                save_state()
                print(f"[ok] Google Sheet: {n} new rows")
            except Exception:
                failures += 1
                print("[FAIL] Google Sheet update failed:\n" + traceback.format_exc())

        # 4. Email
        if state.get("email_done") and not a.resend_email:
            print("[skip] Email already sent for", day)
        elif not (env("SMTP_USER") and env("SMTP_APP_PASSWORD") and env("REPORT_TO")):
            print("[warn] SMTP_USER / SMTP_APP_PASSWORD / REPORT_TO not set; email skipped")
        else:
            c = audit["counts"]
            subject = (f"{'[TEST] ' if a.test else ''}{cfg['company']} daily brief {day}: "
                       f"{c.get('COMPLETED', 0)}/{audit['workers']} completed")
            try:
                send_email(subject, brief, build_html_email(audit, sheet_url, dash_url),
                           env("SMTP_USER"), env("SMTP_APP_PASSWORD"), env("REPORT_TO"))
                state["email_done"] = True
                save_state()
                print(f"[ok] Email sent to {env('REPORT_TO')} (check the inbox to confirm receipt)")
            except Exception:
                failures += 1
                print("[FAIL] Email failed:\n" + traceback.format_exc())

        return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
