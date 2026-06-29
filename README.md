# DevOps Engineer Assessment - On-Prem to Cloud DevOps Toolchain Migration

This repository is a structured proof-of-implementation for migrating a legacy on-prem DevOps toolchain to Azure DevOps, GitHub Actions, Azure Container Registry, and Azure runtime services.

## Scope

- Containerize a Java/Spring Boot monolith using Spring PetClinic as the primary workload.
- Provide an optional secondary workload pattern for Python Flask/FastAPI.
- Convert Jenkins, Bamboo, and GitLab CI patterns into Azure DevOps YAML.
- Design Azure DevOps self-hosted agent usage for private network and enterprise tooling scenarios.
- Provide infrastructure-as-code templates using Bicep and Terraform.
- Provide Kubernetes and App Service/Container Apps deployment patterns.
- Document Jira Server/Data Center to Jira Cloud migration readiness.
- Document ingress, egress, secrets, identity, release governance, rollback, and hypercare.

## Repository Structure

```text
apps/                         Application source folders or fork references
container/                    Dockerfile, docker-compose, NGINX local ingress
pipelines/                    Azure DevOps pipeline and reusable templates
.github/workflows/            GitHub Actions alternate workflow
legacy-migration/             Jenkins/Bamboo/GitLab migration examples and agent design
iac/                          Bicep and Terraform infrastructure templates
k8s/                          Kubernetes manifests
jira-export/                  Mock Jira export location
reports/                      Generated inventory and readiness reports
docs/                         Architecture, runbook, cutover, rollback, hypercare
presentation/                 Final presentation placeholder
```

## How to Use This Repo

1. Fork or clone `spring-projects/spring-petclinic` into `apps/spring-petclinic`.
2. Build locally using the Dockerfile in `container/`.
3. Run local ingress/egress simulation using Docker Compose.
4. Review Azure DevOps pipeline in `pipelines/azure-pipelines.yml`.
5. Review reusable templates under `pipelines/templates/`.
6. Review IaC examples under `iac/bicep` and `iac/terraform`.
7. Review migration documents and reports under `docs/` and `reports/`.

## Assessment Positioning

This is presented as a realistic migration blueprint and proof-of-implementation. Full production Azure deployment is intentionally represented through validated IaC, pipeline definitions, and documented deployment evidence placeholders rather than provisioning customer-grade production infrastructure.
