
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Keep the API and generator as sibling projects
WORKDIR /app/d2c-api

# Install API dependencies
COPY d2c-api/requirements.txt ./requirements.txt
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy API code and configuration
COPY d2c-api/src/ ./src/
COPY d2c-api/config/ ./config/

# Copy the synthetic-data generator
COPY d2c-synthetic-data/ /app/d2c-synthetic-data/

# Prepare the API runtime workspace
RUN mkdir -p /app/d2c-api/runtime/runs

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
