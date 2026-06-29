# Release Governance

## Controls

- Pull request validation before merge.
- Required code review for main branch.
- Build, test, scan, and deploy stages are auditable.
- Production deployment requires environment approval.
- Secrets are not stored in code.
- Container image promotion uses immutable tags.

## Approval Matrix

| Activity | Owner | Approver | Evidence |
|---|---|---|---|
| Code merge | Developer | Tech Lead | Pull request |
| Dev deployment | Pipeline | DevOps | Pipeline run |
| Prod deployment | DevOps | Change Manager/App Owner | Approval record |
| Validation | App Owner | Business Owner | Smoke test result |
