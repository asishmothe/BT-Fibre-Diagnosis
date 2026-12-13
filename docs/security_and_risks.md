# Security and Risk Assessment

## 1. Security Overview

The fibre fault diagnosis prototype applies least privilege,
container isolation, input validation and resource restrictions
to reduce security and operational risks.

## 2. Implemented Security Controls

| Security Control | Implementation |
|---|---|
| Least privilege | Non-root container user |
| Capability restriction | All Linux capabilities dropped |
| Privilege escalation prevention | No-new-privileges enabled |
| Memory restriction | 512 MiB memory limit |
| CPU restriction | One CPU limit |
| Network restriction | Localhost-only port binding |
| Input validation | Validation of submitted measurements |
| Data privacy | Synthetic fibre network dataset |
| CI/CD security | Restricted workflow and package permissions |

## 3. Risk Assessment Methodology

Likelihood and impact are assessed using a scale of 1 to 5.

Risk Score = Likelihood x Impact

- Low: 1-4
- Medium: 5-9
- High: 10-16
- Critical: 17-25

## 4. Risk Register

| ID | Risk | Likelihood | Impact | Score | Level | Mitigation |
|---|---|---:|---:|---:|---|---|
| R01 | Incorrect fault prediction | 3 | 5 | 15 | High | Engineer verification |
| R02 | Unauthorised access | 3 | 4 | 12 | High | Network restrictions and proposed RBAC |
| R03 | Container privilege escalation | 2 | 5 | 10 | High | Non-root user and restricted privileges |
| R04 | Resource exhaustion | 3 | 3 | 9 | Medium | CPU and memory limits |
| R05 | Invalid user input | 3 | 3 | 9 | Medium | Input validation |
| R06 | Sensitive data exposure | 2 | 5 | 10 | High | Synthetic data and proposed encryption |
| R07 | Software vulnerabilities | 3 | 4 | 12 | High | Dependency scanning and updates |
| R08 | CI/CD permission misuse | 2 | 4 | 8 | Medium | Restricted workflow permissions |
| R09 | Application unavailability | 3 | 4 | 12 | High | Proposed monitoring and recovery procedures |
| R10 | Inaccurate fibre route records | 3 | 5 | 15 | High | Record verification and additional OTDR testing |

## 5. Security Testing Evidence

The following security controls were verified using Docker
commands:

- Non-root execution using docker exec and whoami.
- Memory and CPU limits using docker inspect.
- Capability restrictions using docker inspect.
- Privilege escalation prevention using docker inspect.
- Application availability using HTTP status code 200.
- Invalid input handling using automated Pytest tests.

## 6. Ethical and Data Protection Considerations

The prototype uses synthetic data instead of confidential
customer information or actual BT Group network records.

Machine learning predictions are advisory and require
engineer verification.

The system does not automatically modify live network
infrastructure.

## 7. Future Security Improvements

- Multi-factor authentication.
- Role-based access control.
- TLS encryption.
- Automated vulnerability scanning.
- Centralised security monitoring.
- Audit logging.
- Backup and disaster recovery.
- Model performance and drift monitoring.

## 8. Limitations

The risk scores are illustrative initial assessments rather
than measured probabilities from actual BT Group operations.

Enterprise authentication, encryption, vulnerability scanning
and centralised monitoring have not yet been implemented.

Further security testing is required before production use.
