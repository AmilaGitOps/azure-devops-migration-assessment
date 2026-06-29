# Migration Runbook

## Phase 1 - Discovery

1. Collect Jenkinsfiles, Bamboo Specs, and GitLab CI files.
2. Run `tools/pipeline_inventory_analyzer.py`.
3. Classify pipelines by build tool, agent type, secrets, artifact store, deployment target, approvals, and risk.
4. Identify common reusable patterns.

## Phase 2 - Containerization

1. Build application locally.
2. Create Dockerfile.
3. Externalize configuration.
4. Run local Docker Compose simulation.
5. Confirm health endpoint.

## Phase 3 - Pipeline Migration

1. Convert legacy pipeline stages to Azure DevOps YAML.
2. Use reusable templates for build, test, scan, deploy, and smoke test.
3. Connect Azure Key Vault-backed variable groups.
4. Configure environment approvals for production.

## Phase 4 - Deployment

1. Build and scan container image.
2. Push immutable image tag to ACR.
3. Deploy to dev environment.
4. Run smoke test.
5. Promote same image tag to production after approval.

## Phase 5 - Hypercare

1. Monitor pipeline failures.
2. Monitor application health.
3. Track Jira issues.
4. Review rollback readiness.
