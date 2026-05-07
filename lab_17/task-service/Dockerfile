FROM python:3.11-slim

WORKDIR /app

ENV PYTHONPATH=/app

# копируем всё
COPY . .

# устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p generated

# делаем generated пакетом
RUN touch generated/__init__.py

# генерируем grpc код (важно!)
RUN python -m grpc_tools.protoc \
    -I. \
    --python_out=./generated \
    --grpc_python_out=./generated \
    ./task.proto

EXPOSE 50052

CMD ["python", "server.py"]
