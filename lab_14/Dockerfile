FROM python:3.11-slim
RUN pip install helm pytest flake8
WORKDIR /app
COPY . .
CMD ["pytest", "test_helm_chart.py"]