# Autonomous AI Marketing Agency – OpenConstructionERP (course project)

A company run by AI employees. Seven employees each do a daily marketing task
and **report to the Chief of Staff**. The Chief checks every report and sends the
result **to the boss** automatically, three ways:

1. **Google Sheet ledger**: `Timestamp | Agent Name | Task Performed | Output Status`
2. **Excel file**: `ledger/ledger.xlsx` (Ledger + Daily Summary tabs)
3. **Website dashboard**: `dashboard/index.html` (org chart, today's status, history)

…plus a **daily email brief** to the boss's inbox.

Case-study product: [OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP).
Employee framework: [ai-employees](https://github.com/markfulton/ai-employees) (MIT).
This is an independent academic demo, not an official agency for the product.
The employees only produce drafts; nothing is published, sent to customers or paid for.

## Company structure

```
                 Boss (you)
                     ▲  Google Sheet · Excel · Dashboard · Email
              Chief of Staff  (audits all 7, writes the ledger)
                     ▲  one JSON report per employee per day
 ┌──────────┬──────────┬─────────┬──────────┬──────────┬──────────┬────────┐
 GTM Eng.   SEO/AEO    Web Dev   Social     Ad Mgr     Customer   Sales
 market     keywords   site      LinkedIn   campaign   Sat. FAQ   prospect
 research   + FAQ      audit     drafts     plan       replies    list
```

| # | Employee | Daily task |
|---|----------|-----------|
| 1 | Chief of Staff | Audit all 7 employees, update ledger, email the boss |
| 2 | GTM Engineer | Competitor and buyer research; market brief |
| 3 | SEO/AEO Specialist | Keyword research; SEO article and answer-engine FAQ |
| 4 | Web Developer | Read-only website and docs audit; issue list |
| 5 | Social Media Manager | LinkedIn drafts and content calendar |
| 6 | Ad Manager | Campaign plan, draft ads, budget proposal (no spending) |
| 7 | Customer Satisfaction | FAQ and replies to synthetic enquiries |
| 8 | Sales Rep | Company-level prospect list and outreach drafts (not sent) |

Edit `config/agents.json` to change names, tasks or add/remove employees.

## How the reporting works

1. `automation/employee_runner.py` (08:30 on weekdays) runs each employee once with
   Claude Code (`claude -p`), using its kit in `agency/<id>/` as the role reference.
   The employee researches public sources, saves a draft to `outputs/<id>/` and writes
   `reports/<date>/<employee-id>.json` (format in `docs/employee-reporting-contract.md`).
2. `automation/chief_audit.py` reads every report and **verifies** it: the output
   file must exist, be from today and contain real work. A report that says
   COMPLETED without a real file is marked FAILED; an employee with no report is MISSING.
3. `automation/daily_runner.py` writes the ledger (CSV, Excel, Google Sheet),
   rebuilds the dashboard and emails the brief. It is safe to run twice: no
   duplicate rows, no second email.

## Folder layout

```
config/agents.json            company + employee list
agency/<employee>/            installed ai-employees kits (.installed.json inside)
reports/<date>/*.json         daily employee reports + chief-audit.json
outputs/<employee>/           the employees' actual work files
ledger/ledger.csv, .xlsx      local ledger (Excel for the boss)
dashboard/index.html          boss dashboard (open in a browser or host on GitHub Pages)
automation/                   chief_audit.py, reporting.py, dashboard.py, daily_runner.py
scheduler/                    run_daily.bat (Windows) / run_daily.sh (cron)
docs/                         reporting contract, architecture
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env          # then fill in the values
```

**Google Sheet**
1. Google Cloud Console → new project → enable **Google Sheets API**.
2. Create a **service account**, download its JSON key, store it *outside* this folder.
3. Create a Google Sheet with a tab called `Ledger`. Share it with the service
   account's email as **Editor**. Put the ID from the sheet URL in `SHEET_ID`.
4. Optional live dashboard: File → Share → Publish to web → Ledger → CSV; paste
   the link in `SHEET_CSV_URL`.

**Gmail**: turn on 2-Step Verification, create an **App Password**, put it in
`SMTP_APP_PASSWORD`. Set `REPORT_TO` to the boss's inbox.

## Try it with test data first

```bash
python automation/make_test_reports.py --missing sales --fake-complete web-dev
python automation/daily_runner.py --test --dry-run     # local ledger + dashboard only
python automation/daily_runner.py --test               # also Sheet + email ([TEST] subject)
```
Test data goes to `test-data/` only and is labelled `[TEST DATA]`. Don't
present it as real agent output.

## Real daily run

```bash
python automation/employee_runner.py     # the 7 employees do their work (~2 min each)
python automation/daily_runner.py        # Chief audit, ledger, dashboard, Sheet, email
```

Both are scheduled on this PC in Windows Task Scheduler: **AI Agency Employees**
(weekdays 08:30, `schedulerun_employees.bat`) and **AI Agency Daily Run** (weekdays
10:30, `schedulerun_daily.bat`, which also pushes the dashboard to GitHub Pages).
Claude Code must stay signed in (`claude auth status`).

Schedule it **after** the employees' routines finish (e.g. 10:30):
- **Windows**: Task Scheduler → Create Task → Daily 10:30 → Action: `scheduler\run_daily.bat`,
  "Start in" = this folder. Tick "Run task as soon as possible after a scheduled start is missed".
- **macOS / Linux**: `crontab -e` → `30 10 * * 1-5 /full/path/scheduler/run_daily.sh`

The computer must be on and awake at that time. Logs go to `logs/daily_runner.log`.

## Test checklist (for the report)

| Test | How | Pass |
|---|---|---|
| Missing employee | `make_test_reports.py --missing sales` | Sales shows MISSING |
| Fake completion | `--fake-complete web-dev` | Web Dev shows FAILED with reason |
| Duplicate run | run `daily_runner.py` twice | 0 new rows, no 2nd email |
| Sheet | real run | 8 rows with the 4 headers |
| Email | real run | brief arrives; counts match the sheet |
| Autonomy | scheduled run | runs with nobody prompting |

Metrics: completion rate = completed / 7 × 100; ledger coverage = agents logged / 8 × 100.
