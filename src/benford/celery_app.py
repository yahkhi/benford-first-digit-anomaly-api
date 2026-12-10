from celery import Celery

from benford.config import settings

celery_app = Celery("benford", broker=settings.broker_url)


@celery_app.task
def ping(text: str) -> str:
    return f"pong: {text}"
