# Order Management System

A high-performance, microservices-based order management system built with Python and FastAPI. Designed for low-latency order matching and real-time market data streaming using WebSockets.

***

## 🏗️ Architecture

- **Modular Microservices**:
  - `order_service`: Order lifecycle and matching engine
  - `trade_service`: Trade execution and real-time broadcast
  - `snapshot_service`: Order book snapshots and streaming
- **In-Memory Processing**: No disk/network I/O in critical path
- **Real-Time Updates**: WebSockets for live trade and order book data
- **Containerized**: Docker + Docker Compose for consistent deployment

***

## 📁 Project Structure

| Directory/File                         | Purpose                                      |
|----------------------------------------|----------------------------------------------|
| `order_service/`                       | Handles order creation, matching, and lifecycle |
| `trade_service/`                       | Executes trades and broadcasts updates       |
| `snapshot_service/`                    | Serves and streams order book snapshots      |
| `Dockerfile`                           | Base image for all services                  |
| `docker-compose.yml`                   | Orchestrates services                        |
| `requirements.txt`                     | Shared Python dependencies                   |
| `*.postman_collection.json`            | Pre-built Postman test suites                |

***

## ⚙️ Setup & Run

### Option 1: Docker (Recommended)

```bash
docker-compose up --build
```

Services will be available at:
- **Order Service**: `http://localhost:8000`
- **Trade Service**: `http://localhost:8001`
- **Snapshot Service**: `http://localhost:8002`

### Option 2: Run Locally

```bash
pip install -r requirements.txt

uvicorn order_service.main:app --host 0.0.0.0 --port 8000 --reload
uvicorn trade_service.main:app --host 0.0.0.0 --port 8001 --reload
uvicorn snapshot_service.main:app --host 0.0.0.0 --port 8002 --reload
```



## 🔌 WebSocket Streaming

### Endpoints
| Service          | WebSocket URL               |
|------------------|-----------------------------|
| Trade Updates    | `ws://localhost:8001/ws/trades`     |
| Order Book       | `ws://localhost:8002/ws/snapshot`   |



## 🧪 Testing

- Import `order_service_postman_collection.json` and `trades_postman_collection.json` into **Postman** to test REST APIs.

***

## 📝 Logging

View logs:

```bash
docker-compose logs -f
```

Follow a specific service:

```bash
docker-compose logs -f trade_service
```

***

## ✅ Key Features

- **High-throughput matching** with heap-based order book
- **Amortized O(1) critical path** — all operations in memory
- **Real-time streaming** via WebSockets
- **Easy to scale** — stateless services, horizontal scaling ready
- **Dev-friendly** — Docker, reload, logs, and test suites included

***
# AlgoTest
