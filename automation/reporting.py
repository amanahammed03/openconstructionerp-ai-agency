"""Reporting bridges: local ledger (CSV + Excel), Google Sheet, and Gmail.

Google libraries are imported only when the Sheet is used, so the local
ledger, Excel file and dashboard work without them.
"""
from __future__ import annotations

import csv
import html
import os
import smtplib
import time
from email.message import EmailMessage
from pathlib import Path

HEADERS = ["Timestamp", "Agent Name", "Task Performed", "Output Status",
           "Report Date", "Artifact", "Chief Note"]
STATUS_COLORS = {
    "COMPLETED": "C6EFCE", "IN_PROGRESS": "FFEB9C", "BLOCKED": "FCE4D6",
    "FAILED": "FFC7CE", "MISSING": "D9D9D9",
}


def to_row(r: dict) -> list[str]:
    return [r["timestamp"], r["agent"], r["task"], r["status"],
            r["report_date"], r["artifact"], r["chief_note"]]


def _retry(fn, attempts: int = 3, base_delay: float = 2.0):
    for i in range(attempts):
        try:
            return fn()
        except smtplib.SMTPAuthenticationError as e:
            # A rejected login will not fix itself; retrying makes Gmail hang up.
            raise RuntimeError(
                "Gmail rejected the login (%s %s). Check SMTP_USER is the account that "
                "created the App Password, 2-Step Verification is on, and "
                "SMTP_APP_PASSWORD is a current App Password." % (e.smtp_code, e.smtp_error.decode(errors="replace"))
            ) from None
        except Exception:
            if i == attempts - 1:
                raise
            time.sleep(base_delay * (2 ** i))


# ---------------------------------------------------------------- local ledger
def read_local_ledger(csv_path: Path) -> list[list[str]]:
    if not csv_path.is_file():
        return []
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return rows[1:] if rows and rows[0] == HEADERS else rows


def append_local_ledger(csv_path: Path, rows: list[list[str]]) -> int:
    """Append rows not already present (same Report Date + Agent Name). Returns rows added."""
    existing = read_local_ledger(csv_path)
    seen = {(r[4], r[1]) for r in existing if len(r) >= 5}
    new = [r for r in rows if (r[4], r[1]) not in seen]
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    write_header = not csv_path.is_file()
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if write_header:
            w.writerow(HEADERS)
        w.writerows(new)
    return len(new)


def write_excel(csv_path: Path, xlsx_path: Path) -> None:
    """Rebuild a formatted Excel copy of the ledger for the boss."""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter

    rows = read_local_ledger(csv_path)
    wb = Workbook()
    ws = wb.active
    ws.title = "Ledger"
    ws.append(HEADERS)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F3A5F")
        c.alignment = Alignment(vertical="center")
    for r in rows:
        ws.append(r)
        status = r[3] if len(r) > 3 else ""
        if status in STATUS_COLORS:
            ws.cell(row=ws.max_row, column=4).fill = PatternFill("solid", fgColor=STATUS_COLORS[status])
    widths = [26, 24, 50, 15, 13, 48, 50]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    # Summary sheet: status counts per day
    s = wb.create_sheet("Daily Summary")
    statuses = list(STATUS_COLORS)
    s.append(["Report Date"] + statuses + ["Completion %"])
    for c in s[1]:
        c.font = Font(bold=True)
    by_day: dict[str, dict[str, int]] = {}
    for r in rows:
        if len(r) < 5 or r[1] == "Chief of Staff":
            continue
        by_day.setdefault(r[4], {}).setdefault(r[3], 0)
        by_day[r[4]][r[3]] += 1
    for day in sorted(by_day):
        c = by_day[day]
        total = sum(c.values())
        s.append([day] + [c.get(k, 0) for k in statuses]
                 + [round(100 * c.get("COMPLETED", 0) / total, 1) if total else 0])
    s.column_dimensions["A"].width = 14
    xlsx_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(xlsx_path)


# ---------------------------------------------------------------- Google Sheet
def append_google_sheet(rows: list[list[str]], sheet_id: str, creds_file: str,
                        tab: str = "Ledger") -> int:
    """Append rows to the Google Sheet, skipping duplicates. Returns rows added."""
    import gspread  # pip install gspread google-auth

    gc = gspread.service_account(filename=creds_file)
    sh = _retry(lambda: gc.open_by_key(sheet_id))
    try:
        ws = sh.worksheet(tab)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=tab, rows=1000, cols=len(HEADERS))

    values = _retry(ws.get_all_values)
    if not values or values[0][:4] != HEADERS[:4]:
        _retry(lambda: ws.update(range_name="A1", values=[HEADERS]))
        _retry(lambda: ws.format("A1:G1", {"textFormat": {"bold": True}}))
        values = [HEADERS] + (values if values and values[0][:4] != HEADERS[:4] else [])
    seen = {(v[4], v[1]) for v in values[1:] if len(v) >= 5}
    new = [r for r in rows if (r[4], r[1]) not in seen]
    if new:
        _retry(lambda: ws.append_rows(new, value_input_option="RAW"))
    return len(new)


# ---------------------------------------------------------------- email
def build_html_email(audit: dict, sheet_url: str = "", dashboard_url: str = "") -> str:
    color = {"COMPLETED": "#1e7e34", "IN_PROGRESS": "#b8860b", "BLOCKED": "#c55a11",
             "FAILED": "#c00000", "MISSING": "#666666"}
    counts = audit["counts"]
    chips = "".join(
        f'<td style="padding:8px 14px;text-align:center;border:1px solid #e5e5e5">'
        f'<div style="font-size:22px;font-weight:bold;color:{color[s]}">{counts.get(s, 0)}</div>'
        f'<div style="font-size:11px;color:#555">{s}</div></td>'
        for s in color)
    body_rows = ""
    for r in audit["rows"]:
        e = {k: html.escape(str(v)) for k, v in r.items()}
        note = "" if r["status"] == "COMPLETED" else f'<br><i style="color:#777">{e["chief_note"]}</i>'
        body_rows += (
            f'<tr><td style="padding:6px;border-bottom:1px solid #eee"><b>{e["agent"]}</b></td>'
            f'<td style="padding:6px;border-bottom:1px solid #eee">{e["task"]}'
            f'{"<br><span style=color:#444>" + e["summary"] + "</span>" if r["summary"] else ""}{note}</td>'
            f'<td style="padding:6px;border-bottom:1px solid #eee;color:{color.get(r["status"], "#000")};'
            f'font-weight:bold">{e["status"]}</td></tr>')
    links = ""
    if sheet_url:
        links += f'<a href="{html.escape(sheet_url)}">Open the Google Sheet ledger</a><br>'
    if dashboard_url:
        links += f'<a href="{html.escape(dashboard_url)}">Open the dashboard</a>'
    return f"""<div style="font-family:Arial,sans-serif;max-width:720px">
<h2 style="margin-bottom:4px">{html.escape(audit['company'])}</h2>
<div style="color:#555">Daily brief from the Chief of Staff &middot; {audit['report_date']}
&middot; completion rate <b>{audit['completion_rate']}%</b></div>
<table style="border-collapse:collapse;margin:14px 0"><tr>{chips}</tr></table>
<table style="border-collapse:collapse;width:100%;font-size:13px">
<tr style="background:#1f3a5f;color:#fff"><th align="left" style="padding:6px">Agent</th>
<th align="left" style="padding:6px">Task and result</th><th align="left" style="padding:6px">Status</th></tr>
{body_rows}</table><p>{links}</p>
<p style="color:#888;font-size:11px">Automated report. Drafts only; nothing was published or sent to customers.</p></div>"""


def send_email(subject: str, text: str, html_body: str, smtp_user: str,
               app_password: str, to_addr: str) -> None:
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = smtp_user
    msg["To"] = to_addr
    msg.set_content(text)
    msg.add_alternative(html_body, subtype="html")

    def _send():
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as smtp:
            # AUTH PLAIN only: smtplib.login() falls back to AUTH LOGIN after a 535,
            # Gmail then hangs up and the real "bad credentials" error is lost.
            smtp.ehlo()
            smtp.user, smtp.password = smtp_user, app_password.replace(" ", "")
            smtp.auth("PLAIN", smtp.auth_plain)
            smtp.send_message(msg)
    _retry(_send)


_PLACEHOLDERS = ("paste-the-id", "xxxx xxxx", "your.sender@", "boss.inbox@")


def env(name: str, default: str = "") -> str:
    """Read a setting; values still holding the .env.example placeholder count as unset."""
    v = os.environ.get(name, default).strip()
    if any(p in v for p in _PLACEHOLDERS):
        return default
    if name.endswith("CREDENTIALS") and v and not os.path.isfile(v):
        print(f"[warn] {name} points to a file that does not exist: {v}")
        return default
    return v
