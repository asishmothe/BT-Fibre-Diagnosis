# BT Fibre Fault Diagnosis System

## 1. Project Overview

This project is an academic prototype developed for the
COM7333 Enterprise Cloud Computing module at Leeds Trinity
University.

The system uses machine learning to predict possible fibre
network faults based on OTDR measurements, optical power
and link status.

## 2. Project Objectives

- Reduce fibre fault diagnosis time.
- Support engineers in identifying possible network faults.
- Demonstrate containerised application deployment.
- Implement automated testing and CI/CD.
- Apply security and resource management controls.

## 3. Technologies Used

- Python
- Flask
- Scikit-learn
- HTML and CSS
- Gunicorn
- Docker
- Git and GitHub
- GitHub Actions
- GitHub Container Registry
- Pytest

## 4. System Architecture

The user enters fibre measurements through a web interface.
The Flask application processes the inputs and sends them
to the trained machine learning model.

The system displays a possible fault type and recommends
an appropriate action for engineer verification.

## 5. Installation and Deployment

Download the published Docker image:

```bash
docker pull ghcr.io/asishmothe/bt-fibre-diagnosis:latest
```

Run the application:

```bash
docker run -d --name bt-fibre-app-demo --memory=512m --cpus=1 --cap-drop=ALL --security-opt=no-new-privileges:true -p 127.0.0.1:8087:5000 ghcr.io/asishmothe/bt-fibre-diagnosis:latest
```

Open the application in a web browser:

http://localhost:8087

## 6. Security Controls

- Non-root container user.
- Restricted Linux capabilities.
- Prevention of privilege escalation.
- CPU and memory limits.
- Localhost-only network access.
- Application input validation.
- Restricted GitHub workflow permissions.

## 7. Automated Testing

The application includes automated tests for:

- Homepage availability.
- Fibre break prediction.
- Invalid input handling.

Run the tests using:

```bash
python -m pytest tests -v
```

## 8. CI/CD Pipeline

GitHub Actions automates application testing, Docker image
building, container availability checks and image publishing
to GitHub Container Registry.

## 9. Performance Evaluation

Local testing was conducted using 20 HTTP requests.

| Metric | Result |
|---|---:|
| Average response time | 45.71 ms |
| Minimum response time | 29.82 ms |
| Maximum response time | 202.70 ms |
| Container memory usage | 227.4 MiB |
| Memory limit | 512 MiB |
| CPU limit | 1 CPU |

## 10. Project Documentation

Additional technical documentation is available in the
docs directory.

- Architecture
- Deployment guide
- Machine learning evaluation
- Performance results
- Security and risks

## 11. Limitations

The machine learning model uses synthetic data rather than
actual BT Group network records.

Predictions require engineer verification before any
operational decision is made.

This prototype is not connected to a live telecommunications
network and does not automatically perform network changes.

## 12. Academic Disclaimer

This project is developed for educational purposes and is
not an official BT Group application.

Module: COM7333 Enterprise Cloud Computing
