# Employee → Chief reporting contract

Every AI employee reports to the Chief of Staff the same way: at the end of each
daily run it writes **one JSON file** into the shared `reports/` folder.

```
reports/<YYYY-MM-DD>/<employee-id>.json
```

## Record format

```json
{
  "timestamp": "2026-12-01T09:05:00+04:00",
  "agent_id": "gtm-engineer",
  "agent": "GTM Engineer",
  "task": "Competitor and buyer research; daily market brief",
  "status": "COMPLETED",
  "artifact": "outputs/gtm-engineer/2026-12-01-market-brief.md",
  "summary": "Compared 4 construction ERP competitors; 3 buyer pain points found.",
  "next_action": "Track Procore pricing page changes tomorrow."
}
```

`status` must be one of: `COMPLETED`, `IN_PROGRESS`, `BLOCKED`, `FAILED`.

## How the Chief checks the work

The Chief of Staff (`automation/chief_audit.py`) does not trust a record just
because it says COMPLETED. For each employee it checks:

1. The record file exists for today. If not → **MISSING**.
2. The JSON is valid and has the required fields. If not → **FAILED**.
3. The timestamp is today's date.
4. The artifact file exists, was modified today and has real content
   (at least `min_artifact_bytes`). If not → status is downgraded to **FAILED**
   with the reason written in the ledger.

## Text to add to each employee's ROLE / routine instructions

Paste this block into every installed employee (after running its
`INSTALL-PROMPT.md`):

> You are an employee of an independent academic marketing agency for
> OpenConstructionERP (https://github.com/datadrivenconstruction/OpenConstructionERP).
> Use public sources only and cite them. Do not publish, send messages to
> customers, change any live website or spend money; produce drafts only.
> Each day, do your assigned task: **{TASK}**. Save the work to
> `{AGENCY_ROOT}/outputs/{EMPLOYEE_ID}/<today>-<name>.md`.
> When finished, write your report to the Chief of Staff as JSON at
> `{AGENCY_ROOT}/reports/<today>/{EMPLOYEE_ID}.json` using the fields
> timestamp, agent_id, agent, task, status, artifact, summary, next_action.
> If you could not finish, still write the report with status BLOCKED or
> FAILED and explain why in `summary`. Never invent data or metrics.

Replace `{TASK}`, `{EMPLOYEE_ID}` and `{AGENCY_ROOT}` with the values from
`config/agents.json`.
