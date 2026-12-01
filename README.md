# DevOps E2E Project

A beginner-friendly end-to-end DevOps portfolio project: Flask app, automated tests, GitHub Actions CI, Docker, Kubernetes manifests, Terraform starter, and Ansible deployment playbook.

## Quick start (local)
```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000. Health endpoint: http://localhost:5000/health

## Docker
```bash
docker build -t devops-e2e-app:local .
docker run --rm -p 5000:5000 devops-e2e-app:local
```
Or: `docker compose up --build`.

## CI
GitHub Actions runs pytest and builds the Docker image on pushes and pull requests to main.

## Repository layout
- `app.py`: Flask web application and health/version endpoints
- `tests/`: automated tests
- `Dockerfile`, `compose.yaml`: container build and local run
- `.github/workflows/ci.yml`: CI workflow
- `k8s/`: Kubernetes Deployment and Service
- `terraform/`: AWS EC2 starter configuration (review before use)
- `ansible/`: example Linux server setup playbook

## Learning path
1. Run the app and tests locally.
2. Build and run with Docker.
3. Inspect CI on a Pull Request.
4. Practice Kubernetes deployment on a local cluster.
5. Review Terraform and Ansible; use cloud resources only after checking cost/security.

> Cloud infrastructure templates are educational. Review variables, network access, cost, credentials and security before applying. Do not commit secrets.
