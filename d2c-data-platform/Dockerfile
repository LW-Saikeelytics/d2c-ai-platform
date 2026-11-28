
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app/d2c-data-platform

# Install data engineering dependencies
COPY d2c-data-platform/requirements.txt ./requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy pipeline source and configuration
COPY d2c-data-platform/src/ ./src/
COPY d2c-data-platform/config/ ./config/
COPY d2c-data-platform/schemas/ ./schemas/
COPY d2c-data-platform/sql/ ./sql/

# Create isolated output directories
RUN mkdir -p \
    data/raw \
    data/processed \
    data/analytics \
    data/parquet \
    logs \
    reports

# Default to the safe pipeline dry run.
# Actual execution requires --run.

# Validate source schemas before starting the pipeline
ENTRYPOINT ["/bin/sh", "-c", "python -m src.inspection.source_schema_audit && exec python -m src.pipelines.run_with_logging \"$@\"", "--"]