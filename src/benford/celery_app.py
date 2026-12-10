from celery import Celery

from benford.config import settings

celery_app = Celery(
    "benford",
    broker=settings.broker_url,
    include=["benford.tasks"],
)
