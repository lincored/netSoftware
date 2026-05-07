# -------------------------
# Stage 1: Builder
# -------------------------
FROM python:3.11-slim AS builder

# Устанавливаем зависимости сборки
WORKDIR /app

# Копируем requirements.txt и ставим зависимости (кэшируем этот слой)
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Копируем весь код проекта
COPY . .

# -------------------------
# Stage 2: Final
# -------------------------
FROM python:3.11-slim AS final

WORKDIR /app

# Копируем зависимости из builder (только site-packages)
COPY --from=builder /root/.local /root/.local

# Добавляем бинарные пути в PATH
ENV PATH=/root/.local/bin:$PATH

# Копируем только нужные файлы приложения
COPY --from=builder /app/server.py .
COPY --from=builder /app/client ./client

# Указываем порт, который будет слушать контейнер
EXPOSE 8000

# Команда запуска
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
