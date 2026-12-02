"""Builds the boss dashboard (dashboard/index.html) from the local ledger."""
from __future__ import annotations

import json
from pathlib import Path

from reporting import read_local_ledger

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "dashboard" / "template.html"


def _replace_between(text: str, start: str, end: str, value: str) -> str:
    i = text.index(start) + len(start)
    j = text.index(end, i)
    return text[:i] + value + text[j:]


def build_dashboard(csv_path: Path, out_path: Path, company: str, generated_at: str,
                    live_csv_url: str = "") -> Path:
    rows = [
        {"timestamp": r[0], "agent": r[1], "task": r[2], "status": r[3],
         "report_date": r[4], "artifact": r[5], "chief_note": r[6]}
        for r in read_local_ledger(csv_path) if len(r) >= 7
    ]
    data = json.dumps({"company": company, "generated_at": generated_at, "rows": rows},
                      ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8")
    html = _replace_between(html, "/*__DATA__*/", "/*__END__*/", data)
    html = _replace_between(html, "/*__LIVE__*/", "/*__END__*/", json.dumps(live_csv_url))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    return out_path
