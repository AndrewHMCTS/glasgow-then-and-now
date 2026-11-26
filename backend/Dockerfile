FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app
COPY pyproject.toml ./
RUN pip install --no-cache-dir "fastapi>=0.115" "uvicorn[standard]>=0.32" "sqlalchemy>=2.0" \
    "geoalchemy2>=0.15" "psycopg[binary]>=3.2" "alembic>=1.13" "httpx>=0.27" \
    "pydantic-settings>=2.5" "pyyaml>=6.0" "anthropic>=2.14" pytest ruff mypy types-PyYAML
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
