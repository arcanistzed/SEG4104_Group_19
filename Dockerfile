FROM python:3.13-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

COPY requirements-runtime.txt .
RUN python -m pip install --no-cache-dir -r requirements-runtime.txt \
    && useradd --create-home --uid 10001 shiftsync

COPY scheduler/ ./scheduler/
COPY import/hr_import.py import/hr_export_clean.csv ./import/
COPY data/schema.sql ./data/schema.sql
COPY container_demo.py .

USER shiftsync
ENTRYPOINT ["python", "container_demo.py"]
