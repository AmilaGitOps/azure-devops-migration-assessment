# Hypercare Checklist

## Daily Checks

- Pipeline success/failure trend
- Application health endpoint
- Application logs and exceptions
- Container restart count
- Jira migration defects
- User access and permission issues

## Triage Areas

| Area | First Check |
|---|---|
| Build failure | Maven logs and dependency availability |
| Image push failure | ACR login/service connection |
| Deployment failure | Azure permissions and App Service config |
| Runtime failure | App logs and environment variables |
| Jira migration issue | User/group/app compatibility |
