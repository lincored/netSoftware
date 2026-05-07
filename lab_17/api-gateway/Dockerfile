FROM python:3.11-slim

WORKDIR /app

ENV PYTHONPATH=/app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p generated

# делаем generated пакетом
RUN touch generated/__init__.py

# генерируем proto
RUN python -m grpc_tools.protoc \
    -I./protos \
    --python_out=./generated \
    --grpc_python_out=./generated \
    ./protos/task.proto \
    ./protos/user.proto

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
