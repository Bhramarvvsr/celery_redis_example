FROM python:3.11-slim

WORKDIR /app

COPY tasks.py /app

RUN pip install --no-cache-dir celery redis

CMD ["celery", "-A", "tasks", "worker", "--loglevel=info"]
