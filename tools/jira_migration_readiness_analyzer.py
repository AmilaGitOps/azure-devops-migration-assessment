#!/usr/bin/env python3
"""Mock Jira migration readiness analyzer."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "jira-export" / "mock_jira_export.csv"
OUTPUT = ROOT / "reports" / "jira_readiness_report.md"


def main() -> None:
    if not INPUT.exists():
        INPUT.parent.mkdir(parents=True, exist_ok=True)
        INPUT.write_text("project,key,issue_type,status,assignee,updated\nAPP,APP-1,Story,Done,user1,2026-06-01\nAPP,APP-2,Bug,Open,user2,2026-06-15\n", encoding="utf-8")

    rows = list(csv.DictReader(INPUT.open(encoding="utf-8")))
    projects = sorted({r["project"] for r in rows})
    statuses = sorted({r["status"] for r in rows})

    report = f"""# Jira Cloud Migration Readiness Report

## Summary

- Total issues reviewed: {len(rows)}
- Projects: {', '.join(projects)}
- Statuses found: {', '.join(statuses)}

## Readiness Assessment

| Area | Status | Notes |
|---|---|---|
| Projects | Ready for pilot | Validate project schemes and permissions |
| Users and Groups | Needs review | Map inactive users and external accounts |
| Workflows | Needs review | Confirm workflow statuses and transitions |
| Attachments | Pending | Validate attachment volume and migration window |
| Apps/Plugins | High risk | Check Jira Cloud app compatibility |
| Integrations | Needs review | Azure DevOps, GitHub, Jenkins, ServiceNow |

## Recommended Migration Waves

1. Pilot project migration
2. Low-risk internal projects
3. Business-critical projects
4. Archived/read-only projects

## Cutover Notes

- Run JCMA pre-checks.
- Complete test migration.
- Perform UAT.
- Freeze Jira changes during production cutover.
- Provide hypercare support for 1-2 weeks.
"""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(report, encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
