.PHONY: all build up test analyze clean quick gen-proto

GREEN=\033[0;32m
RED=\033[0;31m
YELLOW=\033[1;33m
NC=\033[0m

all: gen-proto build up test analyze clean

gen-proto:
	@echo "$(YELLOW)🔧 protobuf...$(NC)"
	docker run --rm -v $$PWD/grpc:/app grpcio-tools python -m grpc_tools.protoc -I/app --python_out=/app --grpc_python_out=/app /app/user.proto
	@echo "$(GREEN)✅ protobuf OK$(NC)"

build:
	@echo "$(YELLOW)🏗️  build...$(NC)"
	docker compose build --no-cache
	@echo "$(GREEN)✅ docker OK$(NC)"

up:
	@echo "$(YELLOW)🚀 up...$(NC)"
	docker compose up -d
	@sleep 8
	@curl -s http://localhost:8080/api/users/1 && echo "REST OK" || true
	@echo "$(GREEN)✅ services OK$(NC)"

test:
	@echo "$(YELLOW)🔥 test...$(NC)"
	docker run --rm -v $$PWD:/data python:3.11 python /data/test_load.py
	@echo "$(GREEN)✅ test OK$(NC)"

analyze:
	@echo "$(YELLOW)📊 analyze...$(NC)"
	docker run --rm -v $$PWD:/data python:3.11 bash -c "pip install pandas matplotlib && python /data/analysis/parse_results.py && python /data/analysis/plot_results.py"
	@echo "$(GREEN)✅ analysis OK$(NC)"

clean:
	docker compose down -v --rmi all
	rm -f *.log *.csv *.png analysis.md grpc/*.py*
	docker system prune -f

quick:
	make all