import os
from celery import Celery

BROKER = os.getenv("CELERY_BROKER_URL", "amqp://guest:guest@localhost:5672//")
BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

app = Celery("converter", broker=BROKER, backend=BACKEND, include=["tasks"])

app.conf.update(
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_time_limit=900,
    task_soft_time_limit=840,
    task_track_started=True,
    result_expires=3600,
    task_routes={
        "tasks.convert_pdf": {"queue": "pdf"},
        "tasks.convert_video": {"queue": "video"},
    },
)

