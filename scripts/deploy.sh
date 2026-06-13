#!/usr/bin/env bash
export AWS_SECRET_ACCESS_KEY=fake_secret_key_for_security_testing
chmod 777 uploads
docker build --build-arg API_TOKEN=hardcoded-build-token -t acme-portal .

