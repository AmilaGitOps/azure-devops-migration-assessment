# Azure DevOps Self-Hosted Agent Design

## Agent Pool

Recommended pool name: `ado-selfhosted-linux`

## Required Capabilities

- Java 17
- Maven 3.9+
- Docker Engine or rootless container build tool
- Azure CLI
- kubectl
- Helm
- Trivy
- Git
- jq/yq

## Placement

The agent should run in a controlled subnet with outbound HTTPS access to Azure DevOps and Azure Resource Manager. For private deployments, it should have network reachability to private endpoints, AKS private API server, internal App Service Environment, or private artifact repositories.

## Security

- Use short-lived registration tokens only during setup.
- Run agent under a non-root service account where possible.
- Do not store secrets on disk.
- Retrieve deployment secrets from Azure Key Vault or Azure DevOps variable groups.
- Patch and rebuild agent images regularly.

## When to Use Each Agent Model

| Agent Type | Best Use Case |
|---|---|
| Microsoft-hosted | Standard public builds with no private network dependency |
| Self-hosted VM | Private network access or custom enterprise tools |
| VM Scale Set Agent | Autoscaling self-hosted pattern |
| Managed DevOps Pool | Microsoft-managed scale with enterprise control |
