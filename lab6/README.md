# Lab 6 – Kubernetes Multi-Tier Application

## Overview
A 4-tier application deployed on a local Minikube cluster:
Frontend (nginx) → API (httpbin) → Cache (redis) / Database (postgres).

## Architecture
- **frontend**: Deployment, 3 replicas, nginx:alpine, exposed via NodePort Service.
- **api**: Deployment, 2 replicas, kennethreitz/httpbin, exposed via ClusterIP Service (api-service).
- **cache**: Deployment, 1 replica, redis:7-alpine, exposed via ClusterIP Service (cache-service).
- **postgres**: StatefulSet, 1 replica, postgres:16-alpine, with a 1Gi PersistentVolumeClaim,
  exposed via a headless Service (postgres-service).

## How to run
```bash
minikube start --driver=docker
kubectl apply -f k8s/
kubectl get all
minikube service frontend --url
```

## How to clean up
```bash
kubectl delete -f k8s/
minikube stop
```

## Folder structure
- `k8s/` – all Kubernetes manifests
- `screenshots/` – evidence for each task
- `answers.md` – checkpoint question answers