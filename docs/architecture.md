# System Architecture

## 1. Architecture Overview

The BT Fibre Fault Diagnosis System is a containerised
machine learning prototype designed to support fibre
network engineers in identifying possible network faults.

## 2. Application Architecture

```mermaid
flowchart TD
    A[Network Engineer] --> B[Web Browser]
    B --> C[Docker Container - Port 8085]
    subgraph Application
        C --> D[Gunicorn Web Server]
        D --> E[Flask Application]
        E --> F[Input Validation]
        F --> G[Trained ML Model]
        G --> H[Fault Prediction]
        H --> I[Recommended Action]
    end
    I --> B
    B --> J[Engineer Verification]
    K[Synthetic Fibre Dataset] --> L[Model Training]
    L --> G
```

## 3. Architecture Components

| Component | Purpose |
|---|---|
| Web interface | Collects fibre measurements |
| Gunicorn | Serves the Flask application |
| Flask | Processes user requests |
| Input validation | Checks submitted measurements |
| ML model | Predicts possible fibre faults |
| Docker | Provides application isolation |
| Engineer | Verifies predicted faults |

## 4. Security Architecture

The application implements the following controls:

- Non-root container execution.
- Localhost-only port binding.
- 512 MiB memory limit.
- One CPU limit.
- All Linux capabilities dropped.
- Prevention of privilege escalation.
- Application input validation.

## 5. Architecture Limitations

The current implementation operates in a local Docker
environment using synthetic fibre network data.

The system provides recommendations rather than
automatically modifying network infrastructure.

Engineer verification is required before operational
decisions are made.

The prototype is not connected to the actual BT Group
network infrastructure.
