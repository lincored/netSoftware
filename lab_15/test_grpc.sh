#!/bin/bash
HOST="localhost:50051"
PROTO="path/to/your.proto"
CALL="your.Service/YourMethod"
DATA='{"key": "value"}'
for C in 1 10 100; do
  echo "Concurrency: $C"
  ghz --insecure --proto $PROTO --call $CALL --data "$DATA" -c $C -n 10000 $HOST
done