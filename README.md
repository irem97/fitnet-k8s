# Fitnet website op Kubernetes (AKS)

Flask-website van Fitnet die draait in Azure Kubernetes Service.
Elke push naar `main` bouwt via GitHub Actions een nieuw Docker-image,
zet het in Azure Container Registry en rolt het uit naar AKS.

| Bestand | Functie |
|---|---|
| `app.py`, `templates/` | De Flask-website |
| `requirements.txt` | Python-pakketten |
| `Dockerfile` | Bouwt het container-image |
| `k8s/deployment.yaml` | 2 pods van de website |
| `k8s/service.yaml` | LoadBalancer met publiek IP (poort 80) |
| `.github/workflows/deploy.yml` | CI/CD-pipeline |

Benodigde GitHub-secrets: `ACR_USERNAME`, `ACR_PASSWORD`, `KUBE_CONFIG`.
