FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml ./
COPY libs/py ./libs/py
COPY services/gateway ./services/gateway
RUN pip install --no-cache-dir ".[dev]"
ENV PYTHONPATH=/app
EXPOSE 8000
CMD ["uvicorn", "services.gateway.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
