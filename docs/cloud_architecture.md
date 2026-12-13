# Proposed Enterprise Private Cloud Architecture

## 1. Cloud Architecture Overview

The proposed solution uses a private cloud environment
to support intelligent fibre fault diagnosis while
maintaining control over sensitive network information.

The architecture combines private IaaS infrastructure
with a private PaaS application environment.

## 2. Proposed Cloud Architecture Diagram

```mermaid
flowchart TD
    A[Network Engineers] --> B[Secure Access Gateway]

    subgraph PrivateCloud[Enterprise Private Cloud]
        B --> C[Identity and Access Management]
        C --> D[Internal Load Balancer]

        subgraph PaaS[Private PaaS Layer]
            D --> E[Containerised Flask Application]
            E --> F[AI Diagnosis Service]
            F --> G[Fault Recommendation]
        end

        subgraph DataLayer[Private Data Layer]
            H[OTDR Measurements]
            I[Fibre Route Records]
            J[Historical Fault Tickets]
            K[Network Alarms]
        end

        H --> F
        I --> F
        J --> F
        K --> F

        subgraph IaaS[Private IaaS Layer]
            L[Virtual Machines]
            M[Private Networking]
            N[Encrypted Storage]
        end

        L --> E
        M --> D
        N --> DataLayer

        E --> O[Monitoring and Audit Logs]
        F --> O
    end

    G --> P[Engineer Verification]
    P --> Q[Approved Operational Decision]
    P --> R[Engineer Feedback]
    R --> F
```

## 3. Cloud Service Models

| Service Model | Proposed Implementation |
|---|---|
| IaaS | Virtual machines, storage and networking |
| PaaS | Private container application platform |
| SaaS | Not selected for core fault diagnosis |

## 4. Security Controls

- Role-based access control.
- Multi-factor authentication.
- Network segmentation.
- Encryption at rest and in transit.
- Centralised monitoring and audit logging.
- Least privilege access.
- Mandatory engineer approval.

## 5. Business Benefits

- Improved control over sensitive network information.
- Potential reduction in fault diagnosis time.
- Centralised application management.
- Improved consistency of fault recommendations.
- Reduced unnecessary engineer visits.

## 6. Risks and Limitations

Private cloud infrastructure requires investment,
maintenance and skilled technical personnel.

Incorrect predictions and inaccurate fibre route records
may increase diagnosis time.

The proposed architecture requires further testing with
authorised real-world network data.

## 7. Implementation Status

The current prototype demonstrates machine learning,
Docker containerisation, automated testing and CI/CD.

The enterprise private cloud architecture is a proposed
design and has not been deployed within BT Group.

Advanced agentic AI, live network integration, enterprise
identity management and centralised monitoring remain
future development requirements.
