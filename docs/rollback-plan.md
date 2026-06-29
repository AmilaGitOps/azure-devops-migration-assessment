# Rollback Plan

## Rollback Options

| Runtime | Rollback Method |
|---|---|
| App Service for Containers | Reconfigure previous container image tag or slot swap reversal |
| AKS | `kubectl rollout undo deployment/spring-petclinic` |
| Container Apps | Revert to previous revision |

## Rollback Trigger

- Smoke test failure
- High error rate
- Critical security issue
- Business validation failure

## Rollback Steps

1. Stop further production deployment.
2. Identify previous known-good image tag.
3. Execute runtime-specific rollback.
4. Validate health endpoint.
5. Confirm user-facing functionality.
6. Record incident and follow-up actions.
