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

## Run Locally

This repo now includes a simple runnable demo entrypoint for Railway and local testing.

Files used for runtime:

```text
app.py
Procfile
requirements.txt
```

Start locally:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5000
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

Use it only to test scanner coverage and demo reporting workflows.
