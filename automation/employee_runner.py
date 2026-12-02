"""Daily employee run: each AI employee does its task and reports to the Chief.

For every employee in config/agents.json this runs Claude Code headless
(`claude -p`) once, with the employee's kit folder as its role reference.
The employee researches public sources, saves its draft to outputs/ and
writes its JSON report to reports/<date>/<id>.json for the Chief's audit.

    python automation/employee_runner.py                 # all employees, today
    python automation/employee_runner.py --only sales    # one employee
    python automation/employee_runner.py --force         # redo even if a report exists

Safe to run twice: an employee that already reported today is skipped.
If Claude fails or writes no report, a FAILED report is filed with the reason,
so the Chief records a problem instead of a silent MISSING.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chief_audit import ROOT, load_config, _now  # noqa: E402

TOOLS = "WebSearch WebFetch Read Write Edit Glob Grep"
TIMEOUT_MIN = int(os.environ.get("EMPLOYEE_TIMEOUT_MIN", "25"))


def find_claude() -> str:
    exe = os.environ.get("CLAUDE_BIN") or shutil.which("claude")
    if not exe and os.name == "nt":
        cand = Path(os.environ.get("APPDATA", "")) / "npm" / "claude.cmd"
        exe = str(cand) if cand.is_file() else None
    if not exe:
        sys.exit("Claude Code CLI not found. Install it or set CLAUDE_BIN in .env.")
    return exe


def build_prompt(emp: dict, cfg: dict, day: str, now_iso: str) -> str:
    out_rel = emp["expected_output"].replace("YYYY-MM-DD", day)
    rep_rel = f"reports/{day}/{emp['id']}.json"
    kit = f"agency/{emp['id']}"
    return f"""You are the {emp['name']} of an independent academic AI marketing agency.
The client (case study) is {cfg.get('product', 'the product')}: {cfg.get('product_repo', '')}
This is a course project, not an official agency for the product.

Your working directory is the agency root. Your role kit is in `{kit}/`. Read the
opening section of `{kit}/ROLE.md` (the first 80 lines or so) for what your role
is responsible for. Do not run the kit's install prompt, routines, scripts or
schedules, and do not change any file in `{kit}/`.

TODAY'S TASK ({day}): {emp['task']}

Rules:
- Public sources only (the product's GitHub repo, its website and docs, public
  web pages). Cite every source with its URL. Never invent data, quotes or metrics;
  write "not found" where you could not verify something.
- Drafts only: do not publish, post, email, message anyone, change any website,
  sign in anywhere or spend money.
- Keep it focused and useful: roughly 400 to 1200 words of real work.

Deliverables, both required:
1. Save your work as Markdown to `{out_rel}` (create folders as needed). Start it
   with a title, the date {day}, and a "Sources" section at the end.
2. Then write your report to the Chief of Staff as JSON to `{rep_rel}`:
   {{"timestamp": "{now_iso}", "agent_id": "{emp['id']}", "agent": "{emp['name']}",
    "task": "{emp['task']}", "status": "COMPLETED", "artifact": "{out_rel}",
    "summary": "<one or two sentences on what you produced>",
    "next_action": "<what you would do next>"}}
   Use status COMPLETED only if the Markdown file is saved with real content.
   If you could not finish, still write the report with status BLOCKED or FAILED
   and the reason in "summary".

When both files are written, reply with one line: DONE or the problem."""


def file_failure(path: Path, emp: dict, now_iso: str, reason: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "timestamp": now_iso, "agent_id": emp["id"], "agent": emp["name"], "task": emp["task"],
        "status": "FAILED", "artifact": "", "summary": f"Employee run failed: {reason}",
        "next_action": "Check logs/employee_runner.log",
    }, indent=2), encoding="utf-8")


def run_employee(emp: dict, cfg: dict, claude: str, force: bool) -> str:
    now = _now(cfg)
    day, now_iso = now.date().isoformat(), now.isoformat(timespec="seconds")
    report = ROOT / "reports" / day / f"{emp['id']}.json"
    if report.is_file() and not force:
        return "skipped (already reported today)"
    if force:
        report.unlink(missing_ok=True)

    cmd = [claude, "-p", "--allowedTools", TOOLS, "--permission-mode", "acceptEdits",
           "--add-dir", str(ROOT / "agency" / emp["id"]), "--output-format", "text"]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=build_prompt(emp, cfg, day, now_iso), cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=TIMEOUT_MIN * 60)
        tail = (r.stdout or r.stderr or "").strip().splitlines()[-1:] or [""]
        result = f"exit {r.returncode}, {int(time.time() - t0)}s: {tail[0][:200]}"
        if not report.is_file():
            file_failure(report, emp, now_iso, f"no report written ({result})")
            return "FAILED, no report: " + result
    except subprocess.TimeoutExpired:
        if not report.is_file():
            file_failure(report, emp, now_iso, f"timed out after {TIMEOUT_MIN} min")
        return f"timed out after {TIMEOUT_MIN} min"
    try:
        status = json.loads(report.read_text(encoding="utf-8")).get("status", "?")
    except Exception:
        status = "unreadable report"
    return f"{status} ({result})"


def main() -> int:
    ap = argparse.ArgumentParser(description="Run each AI employee's daily task")
    ap.add_argument("--only", nargs="*", help="employee ids to run (default: all)")
    ap.add_argument("--force", action="store_true", help="run again even if already reported today")
    a = ap.parse_args()

    from daily_runner import load_dotenv
    load_dotenv(ROOT / ".env")
    cfg = load_config()
    claude = find_claude()
    emps = [e for e in cfg["employees"] if not a.only or e["id"] in a.only]
    print(f"== Employee run {_now(cfg).isoformat(timespec='seconds')} ({len(emps)} employees)", flush=True)
    for e in emps:
        print(f"[..] {e['name']}", flush=True)
        print(f"[ok] {e['name']}: {run_employee(e, cfg, claude, a.force)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
