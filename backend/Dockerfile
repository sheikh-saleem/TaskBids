# Backend Dockerfile for TaskBid
FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (optional, kept minimal)
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . /app

ENV DJANGO_SETTINGS_MODULE=taskbid_backend.settings

EXPOSE 8000
CMD ["gunicorn", "taskbid_backend.wsgi", "--bind", "0.0.0.0:8000"]
