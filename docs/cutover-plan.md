# Cutover Plan

## Pre-Cutover

- Confirm application image has been built, scanned, and pushed to ACR.
- Confirm Azure resources exist and are configured.
- Confirm secrets are available in Key Vault.
- Confirm rollback image tag is known.
- Confirm production approval group.
- Announce change freeze window.

## Cutover

1. Disable legacy deployment job.
2. Deploy approved image tag using Azure DevOps production stage.
3. Run smoke tests.
4. Validate logs and health probes.
5. Confirm business owner sign-off.

## Post-Cutover

- Monitor application logs.
- Monitor errors and latency.
- Keep legacy deployment path read-only during hypercare.
- Close change record after validation.
