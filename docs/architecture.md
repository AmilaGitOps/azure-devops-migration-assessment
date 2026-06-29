# Target Architecture

## Current State

The enterprise currently uses VMware-hosted applications with Jenkins, Bamboo, GitLab self-managed runners, SSH-based deployment scripts, local Docker engines, Nexus/JFrog, and Jira Server/Data Center.

## Target State

```text
Developer
  -> GitHub or Azure Repos
  -> Pull Request Validation
  -> Azure DevOps Pipeline
  -> Microsoft-hosted or Self-hosted Agent
  -> Maven Test
  -> Docker Build
  -> Container Security Scan
  -> Azure Container Registry
  -> Azure App Service for Containers / AKS / Container Apps
  -> Application Insights and Log Analytics
```

## Security Model

- Azure DevOps service connection uses OIDC/workload identity where possible.
- Runtime identity uses managed identity.
- Secrets are stored in Azure Key Vault.
- Production deployments require Azure DevOps environment approvals.
- Container images are promoted using immutable tags.

## Ingress

Local: User -> NGINX -> Spring PetClinic container.

Azure App Service: User -> HTTPS App Service endpoint -> container.

AKS: User -> Application Gateway or NGINX Ingress -> Kubernetes Service -> Pod.

## Egress

Allowed egress should be explicitly documented and restricted:

| Destination | Port | Purpose |
|---|---:|---|
| Azure Container Registry | 443 | Pull container image |
| Azure Key Vault | 443 | Retrieve secrets |
| Database | 1433/3306/5432 | Application data access |
| External API | 443 | Business integration |
| Azure Monitor | 443 | Logs and metrics |
