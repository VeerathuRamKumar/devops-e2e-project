# Troubleshooting Notes

Use this template when you hit an issue:

- **Symptom:**
- **Commands/logs checked:**
- **Root cause:**
- **Fix:**
- **Prevention:**

Starter checks:
- App: `curl -i http://localhost:5000/health`
- Docker: `docker ps -a`, `docker logs <container>`, `docker inspect <container>`
- Kubernetes: `kubectl get pods -n devops-demo`, `kubectl describe pod <pod> -n devops-demo`, `kubectl logs <pod> -n devops-demo`
- CI: open the failed GitHub Actions job and identify the earliest failing step.
