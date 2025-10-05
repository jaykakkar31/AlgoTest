#!/bin/bash

# Start all services in the background

# Start service with error handling
start_service() {
  local dir=$1
  local port=$2
  if ! cd "$dir"; then
    echo "Error: Directory $dir not found"
    exit 1
  fi
  if ! uvicorn main:app --host 0.0.0.0 --port "$port" --reload; then
    echo "Error: Failed to start service in $dir on port $port"
    exit 1
  fi &
}

start_service "/workspaces/order-api/order_service" 8000
start_service "/workspaces/order-api/trade_service" 8001
start_service "/workspaces/order-api/snapshot_service" 8002

wait