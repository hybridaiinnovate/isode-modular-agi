# Deployment Guide — Isode Omega System (Updated)

This file includes systemd, Kubernetes, Docker, and CI instructions.

## Systemd (Linux)
See `deploy/systemd/README.md` and `deploy/systemd/isode-omega.service` for installation steps.

## Kubernetes
Apply manifests in `deploy/k8s/deployment.yaml`:

```bash
kubectl apply -f deploy/k8s/deployment.yaml
```

## GitHub Actions
CI workflow is at `.github/workflows/ci.yml`. It runs a smoke-test by executing `examples.py` and builds the Docker image.

## Docker
Build and run locally:

```bash
docker build -t isode-omega:1.0 .
docker run --rm -it --name isode_omega isode-omega:1.0 --iterations 100
```

## Notes
- Ensure appropriate users and file permissions for systemd deployment.
- For production, push Docker images to a registry and update Kubernetes image reference.

