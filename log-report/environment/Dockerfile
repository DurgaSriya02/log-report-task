FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    jq \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    pytest==8.1.1 \
    pytest-json-ctrf==0.2.1

WORKDIR /app

COPY app.py /app/app.py

COPY environment/access.log /app/access.log
COPY tests/ /tests/

ENV PYTHONUNBUFFERED=1
