# Acme Portal Sample Vulnerable Repo

This is a realistic but intentionally vulnerable full-stack sample app used to test `scan.sh`.

It contains:

```text
backend/      Python API-style backend
frontend/     JavaScript frontend
config/       application and nginx-style config
database/     seed and backup data
infra/        Terraform
k8s/          Kubernetes manifests
.github/      CI/CD workflow
scripts/      deployment/helper scripts
public/       web-servable files
```

## Important

This repo is not meant to run in production.

It intentionally contains:

```text
hardcoded secrets
.env file
private key
debug mode
unsafe auth/session code
unsafe redirects
SSRF patterns
unsafe uploads
Docker/Kubernetes/Terraform mistakes
CI/CD secret leakage
old dependencies
```

Use it only to test scanner coverage.

