# Deployment Guide

## 1. Overview

This guide describes how to deploy the BT Fibre Fault
Diagnosis prototype using Docker and GitHub Container
Registry (GHCR).

## 2. System Requirements

- Docker Engine or Docker Desktop.
- Internet connection.
- Minimum 512 MiB container memory allocation.
- One CPU allocated to the container.
- Web browser.

## 3. Download the Docker Image

Pull the published application image from GHCR.

```bash
docker pull ghcr.io/asishmothe/bt-fibre-diagnosis:latest
```

## 4. Secure Container Deployment

Deploy the application with resource restrictions
and security controls.

```bash
docker run -d --name bt-fibre-deployment --memory=512m --cpus=1 --cap-drop=ALL --security-opt=no-new-privileges:true -p 127.0.0.1:8087:5000 ghcr.io/asishmothe/bt-fibre-diagnosis:latest
```

The container runs with limited resources and restricted
privileges. Localhost binding prevents direct external
network access.

## 5. Verify Deployment

Check the running container.

```bash
docker ps
```

Check application logs.

```bash
docker logs bt-fibre-deployment
```

Open the application in a web browser.

http://127.0.0.1:8087

Enter fibre measurements and verify that the application
returns a possible fault and recommended action.

## 6. Monitor Resource Usage

```bash
docker stats bt-fibre-deployment --no-stream
```

Monitor CPU usage, memory consumption and network activity.

## 7. Container Management

Stop the application.

```bash
docker stop bt-fibre-deployment
```

Restart the application.

```bash
docker start bt-fibre-deployment
```

Remove the stopped container.

```bash
docker rm bt-fibre-deployment
```

## 8. Deployment Limitations

The prototype has been tested in a local Docker
environment using synthetic fibre data.

Production deployment would require additional controls,
including authentication, HTTPS, centralised monitoring,
backup procedures and network access management.

The application is not connected to the actual BT Group
network infrastructure.