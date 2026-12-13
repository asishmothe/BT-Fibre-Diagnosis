# CI/CD Pipeline Architecture

## 1. Overview

GitHub Actions automates application testing, Docker image
building, container verification and publishing to GitHub
Container Registry (GHCR).

## 2. CI/CD Pipeline Diagram

```mermaid
flowchart TD
    A[Developer - VS Code] --> B[Git Commit and Push]
    B --> C[GitHub Repository]
    C --> D[GitHub Actions]
    D --> E[Install Dependencies]
    E --> F[Run Automated Tests]
    F --> G{Tests Passed?}
    G -->|No| H[Pipeline Failed]
    G -->|Yes| I[Build Docker Image]
    I --> J[Run Secure Container]
    J --> K{Availability Check Passed?}
    K -->|No| H
    K -->|Yes| L[Publish Docker Image]
    L --> M[GitHub Container Registry]
    M --> N[Manual Docker Pull]
    N --> O[Local Container Deployment]
    O --> P[Engineer Verification]
```

## 3. Pipeline Components

| Component | Purpose |
|---|---|
| Git | Source code version control |
| GitHub | Remote repository |
| GitHub Actions | Workflow automation |
| Pytest | Automated application testing |
| Docker | Application containerisation |
| GHCR | Container image distribution |
| HTTP availability check | Application verification |

## 4. Pipeline Results

The successful publishing workflow completed in 2 minutes
and 11 seconds.

Both the test-and-build and publish-image jobs completed
successfully.

## 5. Troubleshooting and Improvements

Initial pipeline failures included container readiness,
YAML syntax errors and registry permission restrictions.

These issues were resolved through improved readiness
checks, corrected YAML syntax and appropriate package
write permissions.

## 6. Limitations

The pipeline automates testing, building and publishing.
Deployment from the container registry is performed manually.

Automatic production deployment is not implemented.
