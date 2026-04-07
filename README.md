# 🔍 Observability Playground

A **complete, beginner-friendly observability learning project** featuring a modern FastAPI application with comprehensive monitoring using Prometheus and Grafana. Perfect for understanding observability concepts and best practices.

## 📚 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation-setup)
- [Running the Project](#running-the-project)
- [Accessing the Services](#accessing-the-services)
- [Understanding the Code](#understanding-the-code)
- [Configuring Prometheus & Grafana](#configuring-prometheus-grafana)
- [Creating Dashboards](#creating-dashboards)
- [Demo Endpoints](#demo-endpoints)
- [Metrics Explained](#metrics-explained)
- [Best Practices Used](#best-practices-used)
- [Troubleshooting](#troubleshooting)
- [Next Steps](#next-steps)
- [License](#license)
- [Contributing](#contributing)
- [Tips for Learning](#tips-for-learning)

## 🎯 Overview

**Observability Playground** is an educational project that demonstrates modern observability practices. It includes:

- **FastAPI Application**: A production-ready API with multiple demo endpoints
- **Prometheus**: Time-series database for metrics collection
- **Grafana**: Beautiful dashboards for metrics visualization
- **Docker Compose**: Easy one-command setup
- **Comprehensive Documentation**: Comments throughout code and guides

This project teaches you:
- How to instrument applications with Prometheus metrics
- Different types of metrics (Counter, Gauge, Histogram, Summary)
- How to structure FastAPI applications for observability
- Dashboard creation and metric querying
- Container orchestration with Docker

## ✨ Key Features

### 🚀 Modern Technology Stack
- **FastAPI**: High-performance async web framework
- **Prometheus**: Industry-standard metrics collection
- **Grafana**: Professional data visualization
- **Docker**: Containerized everything for easy deployment

### 📊 Comprehensive Metrics
- HTTP request metrics (count, duration, body size)
- Exception tracking by type and endpoint
- Business logic metrics (number processing, fibonacci calculations)
- Health check metrics
- Active task tracking

### 🏗️ Professional Code Organization
- Modular architecture with separate concerns
- Configuration management
- Middleware for automatic metrics collection
- Organized routes with clear separation
- Extensive inline documentation

### 📚 Learning-Focused
- Comments explaining every concept
- Multiple demo endpoints
- Example Grafana dashboard included
- Comprehensive README
- Best practices implemented throughout

## 📁 Project Structure

```
observability-playground/
├── app/
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # FastAPI application factory
│   ├── config.py                # Configuration management
│   ├── metrics.py               # Prometheus metrics definitions
│   ├── middleware.py            # Metrics collection middleware
│   └── routes/
│       ├── __init__.py          # Route package initialization
│       ├── health.py            # Health checks and metrics endpoint
│       └── demo.py              # Demo endpoints with instrumentation
├── config/
│   ├── prometheus.yml           # Prometheus configuration
│   └── grafana/
│       ├── datasources.yaml     # Grafana datasource setup
│       ├── dashboards.yaml      # Grafana dashboard provisioning
│       └── dashboards/
│           └── fastapi-observability.json  # Example dashboard
├── main.py                      # Application entry point
├── Dockerfile                   # Multi-stage Docker build
├── docker-compose.yml           # Docker Compose configuration
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore patterns
└── README.md                    # This file
```

### Directory Explanations

- **app/**: Application source code
  - `main.py`: Creates FastAPI app with all configuration
  - `config.py`: Application settings (host, port, etc.)
  - `metrics.py`: All Prometheus metric definitions with documentation
  - `middleware.py`: Automatic metrics collection for every request
  - `routes/`: API endpoints organized by functionality

- **config/**: Configuration files for external services
  - `prometheus.yml`: Tells Prometheus where to scrape metrics
  - `grafana/`: Grafana datasource and dashboard configurations

- **main.py**: Entry point to run with `python main.py`

## 📋 Prerequisites

Before you begin, ensure you have:

- **Docker** (version 20.10+): [Install Docker](https://docs.docker.com/get-docker/)
- **Docker Compose** (version 2.0+): Usually comes with Docker Desktop
- **Git**: [Install Git](https://git-scm.com/downloads)

### Verify Installation

```bash
docker --version
docker compose version
git --version
```

## 🛠️ Installation & Setup

### Step 1: Clone the Repository

```bash
# Clone the project
git clone https://github.com/yourusername/observability-playground.git
cd observability-playground

# Optional: Create and activate a virtual environment for local development
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies (Optional for Local Development)

If you want to run the app locally without Docker:

```bash
pip install -r requirements.txt
```

### Step 3: Verify Directory Structure

The project should look like:

```bash
ls -la
# Should show:
# app/
# config/
# main.py
# Dockerfile
# docker-compose.yml
# requirements.txt
# README.md
```

## 🚀 Running the Project

### Option 1: Run with Docker Compose (Recommended)

This is the easiest way to get everything running:

```bash
# Start all services (app, Prometheus, Grafana)
docker compose up --build

# Expected output should show all services starting
# You should see: "Application startup complete"
```

This command:
1. Builds the Docker image for the FastAPI app
2. Starts the FastAPI application on port 5000
3. Starts Prometheus on port 9090 (scrapes metrics every 5 seconds)
4. Starts Grafana on port 3000

### Option 2: Run Locally (Development)

If you have Python installed and want to test without Docker:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py

# The app starts on http://localhost:5000
```

Then start Prometheus and Grafana separately if desired.

### Stopping Services

```bash
# Stop all running containers
docker compose down

# Stop and remove volumes (reset data)
docker compose down -v
```

## 🌐 Accessing the Services

Once everything is running, access the services at:

### FastAPI Application
- **URL**: http://localhost:5000
- **Swagger UI (Interactive Docs)**: http://localhost:5000/docs
- **ReDoc (API Docs)**: http://localhost:5000/redoc
- **Metrics**: http://localhost:5000/health/metrics
- **Liveness Probe**: http://localhost:5000/health/live
- **Readiness Probe**: http://localhost:5000/health/ready

### Prometheus
- **URL**: http://localhost:9090
- **Targets Status**: http://localhost:9090/targets
- **Query Console**: http://localhost:9090/graph

### Grafana
- **URL**: http://localhost:3000
- **Login**: 
  - Username: `admin`
  - Password: `admin`
  - (Anonymous access enabled for ease of use)

## 🧠 Understanding the Code

### Application Architecture

The application follows a modular, production-like structure:

```
Request Flow:
1. Request arrives at MetricsMiddleware
   ↓
2. Middleware records start time and request size
   ↓
3. Request routed to appropriate handler
   ↓
4. Handler executes business logic
   ↓
5. Handler may record custom metrics
   ↓
6. Response sent back through middleware
   ↓
7. Middleware records latency and response size
   ↓
8. Response sent to client
```

### Key Concepts

#### 1. Configuration Management (`config.py`)

Settings are managed through environment variables using Pydantic:

```python
class Settings(BaseSettings):
    app_name: str = "Observability Playground"
    host: str = "0.0.0.0"
    port: int = 5000
```

This makes the app configurable without changing code.

#### 2. Metrics Definition (`metrics.py`)

All metrics are defined in one place for easy reference:

```python
# Counter: continuously increasing
HTTP_REQUEST_TOTAL = Counter(
    name='http_requests_total',
    documentation='Total number of HTTP requests',
    labelnames=['method', 'endpoint', 'status_code'],
)

# Histogram: distribution of values
HTTP_REQUEST_DURATION_SECONDS = Histogram(
    name='http_request_duration_seconds',
    documentation='HTTP request latency',
    labelnames=['method', 'endpoint', 'status_code'],
)
```

See [Metrics Explained](#metrics-explained) for details.

#### 3. Automatic Metrics Collection (`middleware.py`)

Middleware automatically collects metrics for ALL requests:

```python
class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        duration = time.time() - start_time
        
        # Record metrics
        HTTP_REQUEST_TOTAL.inc()
        HTTP_REQUEST_DURATION_SECONDS.observe(duration)
        
        return response
```

This is powerful because:
- No instrumentation needed in endpoint code
- Consistent metric collection
- Easy to understand and debug

#### 4. Route Organization

Health checks and metrics are in `routes/health.py`:

```python
@router.get("/metrics")
async def metrics() -> Response:
    """Expose Prometheus metrics."""
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
```

Demo endpoints are in `routes/demo.py` with business logic.

### Adding Your Own Metrics

To add a new metric:

1. **Define it in `metrics.py`**:
```python
MY_METRIC = Counter(
    name='my_metric',
    documentation='Description',
)
```

2. **Use it in your endpoint**:
```python
@app.get("/my-endpoint")
def my_endpoint():
    MY_METRIC.inc()  # Or .observe() for Histogram
    return {"data": "result"}
```

## 📊 Configuring Prometheus & Grafana

### Understanding Prometheus Configuration

**File**: `config/prometheus.yml`

Key sections:

```yaml
global:
  scrape_interval: 15s  # How often to collect metrics
  
scrape_configs:
  - job_name: 'fastapi-app'
    scrape_interval: 5s   # Scrape this app every 5s
    static_configs:
      - targets: ['app:5000']  # Where to find metrics
    metrics_path: '/health/metrics'  # Metrics endpoint
```

### Verifying Prometheus Configuration

1. Go to http://localhost:9090/targets
2. You should see `fastapi-app` with status **UP** (green)
3. Click on it to see metrics being scraped

If status is **DOWN** (red):
- Check if the FastAPI app is running
- Verify the endpoint URL is correct
- Check Docker network connectivity

### Connecting Prometheus to Grafana (Already Configured!)

The project comes pre-configured, but here's what was set up:

1. **Datasource Configuration** (`config/grafana/datasources.yaml`):
   - Tells Grafana to connect to Prometheus at `http://prometheus:9090`
   - Set as default datasource
   - Automatically provisioned on startup

2. **Verification**:
   - Go to Grafana → Configuration → Data Sources
   - You should see "Prometheus" as the default

### Manual Configuration (If Needed)

If you need to manually configure datasources:

1. Go to http://localhost:3000 (Grafana)
2. Click **Configuration** → **Data Sources**
3. Click **Add data source**
4. Select **Prometheus**
5. Set URL to: `http://prometheus:9090`
6. Click **Test** (should show green "Success")
7. Click **Save & Test**

## 📈 Creating Dashboards

### Using the Pre-built Dashboard

An example dashboard is included and should be automatically loaded:

1. Go to http://localhost:3000
2. Look for "FastAPI Observability Dashboard" in the sidebar
3. Explore the panels and metrics

### Creating Your Own Dashboard

#### Step 1: Generate Some Metrics

First, generate traffic by visiting demo endpoints:

```bash
# Terminal 1: Generate some requests
curl http://localhost:5000/api/hello
curl "http://localhost:5000/api/process-number?number=42"
curl "http://localhost:5000/api/fibonacci/10"
curl http://localhost:5000/api/random-status
```

#### Step 2: Create Dashboard

1. Go to Grafana → **+** → **Dashboard**
2. Click **Add new panel**
3. Choose Prometheus as datasource
4. Enter a query (examples below)

#### Step 3: Example Queries

**Request Rate** (requests per second):
```promql
rate(http_requests_total[1m])
```

**Request Count by Endpoint**:
```promql
http_requests_total
```

**99th Percentile Latency**:
```promql
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[1m]))
```

**Total Exceptions**:
```promql
application_exceptions_total
```

**Error Rate Percentage**:
```promql
(rate(http_requests_total{status_code=~"5.."}[1m]) / rate(http_requests_total[1m])) * 100
```

#### Step 4: Customize

- Set **Title**: e.g., "Request Success Rate"
- Choose **Visualization**: Graph, Stat, Gauge, Table, etc.
- Adjust **Time Range**: Last hour, day, week
- Set **Refresh Rate**: Auto, every 10s, etc.
- Add **Alerts** (optional, for notifications)

### Dashboard Best Practices

1. **Group Related Metrics**: HTTP metrics together, application metrics together
2. **Use Suitable Visualizations**:
   - **Counters** → Stat (single number)
   - **Time Series** → Graph/Timeseries
   - **Distributions** → Heatmap
3. **Add Descriptions**: Help your team understand what they're looking at
4. **Set Appropriate Time Ranges**: Don't look at months of data for debugging
5. **Use Color Coding**: Red for errors, yellow for warnings, green for healthy

## 🔌 Demo Endpoints

The application includes several demo endpoints for testing:

### 1. Health Checks

```bash
# Liveness probe (is app running?)
curl http://localhost:5000/health/live

# Readiness probe (is app ready for requests?)
curl http://localhost:5000/health/ready

# Prometheus metrics
curl http://localhost:5000/health/metrics
```

### 2. Hello Endpoint

```bash
curl http://localhost:5000/api/hello

# Response:
# {
#   "message": "Hello from the Observability Playground!",
#   "status": "success"
# }
```

### 3. Process Number

```bash
curl "http://localhost:5000/api/process-number?number=42"

# Response:
# {
#   "number": 42,
#   "is_integer": true,
#   "is_even": true,
#   "square": 1764,
#   "square_root": 6.4807...
# }
```

### 4. Fibonacci Calculation

```bash
curl "http://localhost:5000/api/fibonacci/10"

# Response:
# {
#   "position": 10,
#   "fibonacci_value": 55,
#   "computation_time_seconds": 0.000123
# }
```

### 5. Simulate Delay

```bash
curl -X POST "http://localhost:5000/api/simulate-delay?delay_seconds=2"

# Response (after 2 seconds):
# {
#   "message": "Operation completed",
#   "requested_delay": 2.0,
#   "status": "success"
# }
```

### 6. Random Status

```bash
curl http://localhost:5000/api/random-status

# 60% chance: {"status": "success", "code": 200}
# 30% chance: 503 Service Unavailable
# 10% chance: 400 Bad Request
```

### 7. Trigger Error

```bash
curl "http://localhost:5000/api/crash?error_type=key_error"

# Response: 500 Internal Server Error (error is recorded in metrics)
```

## 📊 Metrics Explained

### HTTP Metrics

#### `http_requests_total` (Counter)
Tracks total number of requests.

**Labels**: `method`, `endpoint`, `status_code`

**Example queries**:
```promql
# Total requests
http_requests_total

# Requests to /api/hello endpoint
http_requests_total{endpoint="/api/hello"}

# Successful requests (2xx status codes)
http_requests_total{status_code=~"2.."}
```

#### `http_request_duration_seconds` (Histogram)
Measures latency of each request.

**Labels**: `method`, `endpoint`, `status_code`

**Buckets**: 0.01s, 0.05s, 0.1s, 0.25s, 0.5s, 1s, 2.5s, 5s, 10s

**Example queries**:
```promql
# Average latency
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# 95th percentile latency
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[1m]))

# 99th percentile latency
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[1m]))
```

#### `http_request_body_bytes_total` (Counter)
Total bytes of all request bodies.

#### `http_response_body_bytes_total` (Counter)
Total bytes of all response bodies.

### Application Metrics

#### `application_exceptions_total` (Counter)
Counts exceptions by type and endpoint.

**Labels**: `exception_type`, `endpoint`

**Example queries**:
```promql
# All exceptions
application_exceptions_total

# Exceptions per endpoint
application_exceptions_total{endpoint="/api/crash"}
```

#### `processed_numbers_total` (Counter)
Counts how many numbers have been processed.

**Labels**: `operation`

#### `processed_numbers_summary` (Histogram)
Distribution of number values processed.

#### `active_processing_tasks` (Gauge)
Current number of ongoing tasks.

**Example queries**:
```promql
# Current active tasks
active_processing_tasks

# Max active tasks in last hour
max_over_time(active_processing_tasks[1h])
```

#### `fibonacci_calculations_total` (Counter)
How many fibonacci calculations performed.

#### `fibonacci_computation_seconds` (Histogram)
Time taken to compute fibonacci numbers.

### Health Metrics

#### `health_check_passed_total` (Counter)
Successful health checks.

#### `health_check_failed_total` (Counter)
Failed health checks.

## ✅ Best Practices Used

This project implements observability best practices:

### 1. **Metric Naming Convention**
Following Prometheus conventions:
- `<namespace>_<subsystem>_<name>_<unit>`
- Example: `http_request_duration_seconds`

### 2. **Appropriate Metric Types**
- **Counter**: For continuously increasing values (requests, errors)
- **Gauge**: For values that can go up/down (active tasks)
- **Histogram**: For distributions (latencies, sizes)
- **Summary**: For percentiles

### 3. **Meaningful Labels**
- Never use unbounded labels (could create cardinality explosion)
- Use labels for dimensions (method, endpoint, status_code)
- Examples: `{method="GET", endpoint="/api/hello", status_code="200"}`

### 4. **Documentation**
- Every metric has docstring explaining purpose
- Every endpoint has documentation
- Code includes inline comments explaining concepts

### 5. **Modular Organization**
- Clear separation of concerns
- One metrics definition file
- One middleware for collection
- Routes organized by functionality

### 6. **Error Handling**
- Global exception handler that tracks errors
- Ensures all exceptions are visible in metrics
- Errors don't break monitoring

### 7. **Health Checks**
- Liveness probe: Is the app running?
- Readiness probe: Is the app ready for requests?
- Used by Kubernetes and load balancers

### 8. **Configuration Management**
- Settings centralized in `config.py`
- Easy to override via environment variables
- No hardcoding of values

### 9. **Production-Ready Features**
- Multi-stage Docker build (smaller images)
- Health checks in Docker
- Proper logging
- Graceful shutdown
- Async endpoints

## 🔧 Troubleshooting

### Services Won't Start

**Problem**: `docker compose up` fails with error

**Solution**:
```bash
# Check if ports are already in use
lsof -i :5000  # FastAPI
lsof -i :9090  # Prometheus
lsof -i :3000  # Grafana

# Stop conflicting services or use different ports
# Then try again:
docker compose up
```

### Can't Access http://localhost:5000

**Problem**: Connection refused

**Solution**:
```bash
# Check if container is running
docker ps

# View logs
docker logs observability_app

# Restart containers
docker compose restart app
```

### Prometheus Shows "UP DOWN" Status

**Problem**: Targets status shows DOWN

**Solution**:
1. Check if FastAPI app is running: `docker ps`
2. Check app logs: `docker logs observability_app`
3. Verify metrics endpoint: `curl http://localhost:5000/health/metrics`
4. Ensure Prometheus config has correct endpoint

### No Data in Grafana

**Problem**: Dashboards empty, no metrics showing

**Solution**:
1. Verify Prometheus is scraping: http://localhost:9090/targets
2. Generate some requests: `curl http://localhost:5000/api/hello`
3. Wait 10-15 seconds for Prometheus to collect metrics
4. Try Prometheus query directly: http://localhost:9090

### Docker Compose Permission Denied

**Problem**: Permission denied when using docker compose

**Solution**:
```bash
# Use sudo (not ideal)
sudo docker compose up

# OR add user to docker group (better)
sudo usermod -aG docker $USER
newgrp docker
docker compose up
```

### Out of Disk Space

**Problem**: Docker containers won't start due to disk space

**Solution**:
```bash
# Clean up old containers and volumes
docker compose down -v  # This removes volumes!
docker system prune

# Or just remove the project volumes
docker volume prune
```

## 🚀 Next Steps

### Learning Path

1. **Understand Metrics** (5 min)
   - Read [Metrics Explained](#metrics-explained)
   - Look at `app/metrics.py`

2. **Generate Data** (10 min)
   - Run demo endpoints
   - Generate some requests

3. **Query Prometheus** (15 min)
   - Visit http://localhost:9090
   - Try queries from [Metrics Explained](#metrics-explained)

4. **Create Dashboards** (20 min)
   - Follow [Creating Dashboards](#creating-dashboards)
   - Create custom metric visualizations

5. **Add Your Own Metrics** (30 min)
   - Edit `app/metrics.py` - add new metric
   - Edit `app/routes/demo.py` - record the metric
   - Create dashboard to visualize it

### Advanced Topics

- **Alerting**: Add alert rules for anomalies
- **Service-to-Service**: Monitor multiple services
- **Distributed Tracing**: Add OpenTelemetry/Jaeger
- **Log Aggregation**: Add ELK stack or Loki
- **Performance Testing**: Load test and observe metrics
- **Production Deployment**: Deploy to Kubernetes with monitoring

### Further Reading

- [Prometheus Documentation](https://prometheus.io/docs)
- [Grafana Documentation](https://grafana.com/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Observability Engineering Book](https://www.oreilly.com/library/view/observability-engineering/9781492076438/)

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Fix bugs
- Improve documentation
- Add new endpoints
- Enhance dashboards
- Share improvements

## 💡 Tips for Learning

1. **Don't Just Read**: Actually run the code and explore
2. **Change Things**: Modify endpoints and see what happens to metrics
3. **Query Prometheus**: Learn PromQL by experimenting
4. **Create Dashboards**: Building is the best way to learn
5. **Ask Questions**: Comment in code asking "why?" and "what if?"

---

**Happy Monitoring! 📊🚀**

Built with ❤️ for learning observability
