from celery import Celery

celery = Celery(
    "my_app",
    broker="redis://redis:6379/0",   # Use service name 'redis' for Docker networking
    backend="redis://redis:6379/1"
)
