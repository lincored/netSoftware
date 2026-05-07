# Architecture

## Services

### API Gateway
- Protocol: REST (FastAPI)
- Role: Entry point for clients
- Communicates with TaskService and UserService via gRPC

### Task Service
- Protocol: gRPC
- Database: PostgreSQL
- Stores and manages tasks

### User Service
- Protocol: gRPC
- Stores users

## Communication

Client → API Gateway → gRPC → Services

## Databases
- PostgreSQL for tasks
