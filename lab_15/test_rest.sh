#!/bin/bash
URL="http://localhost:8080/api/endpoint"
for C in 1 10 100; do
  echo "Concurrency: $C"
  wrk -t12 -c$C -d30s --latency $URL
done