# Application Performance Evaluation

## 1. Testing Objective

Performance testing was conducted to evaluate application
response time, resource consumption and availability
within a restricted Docker environment.

## 2. Testing Environment

- Docker Desktop on Windows.
- Flask application with Gunicorn.
- Two Gunicorn workers.
- One CPU allocation.
- 512 MiB memory limit.
- Localhost port 8085.

## 3. Response Time Results

A total of 20 HTTP requests were measured using
PowerShell.

| Metric | Result |
|---|---:|
| Total requests | 20 |
| Average response time | 45.71 ms |
| Minimum response time | 29.82 ms |
| Maximum response time | 202.70 ms |
| HTTP availability check | 200 OK |

## 4. Container Resource Utilisation

| Resource | Observed Result |
|---|---:|
| CPU usage | 0.02% |
| Memory usage | 227.4 MiB |
| Memory limit | 512 MiB |
| Memory utilisation | 44.41% |
| CPU allocation | 1 CPU |

## 5. Critical Evaluation

The application achieved an average response time
of 45.71 milliseconds during local testing.

The observed memory consumption remained below
the configured container memory limit.

However, the maximum response time of 202.70
milliseconds demonstrates variation between requests.

Resource restrictions help reduce the risk of excessive
resource consumption and support predictable allocation
of infrastructure resources.

## 6. Business Implications

Efficient resource utilisation could reduce infrastructure
requirements and operational costs in a future private
cloud deployment.

However, actual cost savings would depend on production
workloads, infrastructure costs and operational demand.

## 7. Testing Limitations

Testing was conducted in a local Docker environment
with a limited number of HTTP requests.

The resource measurements represent a snapshot rather
than peak resource consumption under sustained load.

The results do not demonstrate enterprise-scale
performance or concurrent user capacity.

## 8. Future Improvements

- Conduct concurrent user load testing.
- Perform sustained stress testing.
- Measure prediction-specific response times.
- Introduce centralised application monitoring.
- Evaluate horizontal scaling.
- Monitor CPU and memory utilisation over time.
