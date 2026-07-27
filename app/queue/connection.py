from rq import Queue

from app.cache.redis import get_redis


def get_evaluation_queue() -> Queue:
    return Queue("evaluations", connection=get_redis(), default_timeout=300)
