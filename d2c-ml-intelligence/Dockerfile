
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app/d2c-ml-intelligence

# Install ML dependencies
COPY d2c-ml-intelligence/requirements.txt ./requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt

# Copy existing ML source and configuration
COPY d2c-ml-intelligence/src/ ./src/
COPY d2c-ml-intelligence/config/ ./config/
COPY d2c-ml-intelligence/main.py ./main.py

# Prepare experiment tracking storage
RUN mkdir -p /app/d2c-ml-intelligence/experiments

# Default to the data-loader verification.
# Model experiments will be launched explicitly.
CMD ["python", "-m", "src.data_loader"]
