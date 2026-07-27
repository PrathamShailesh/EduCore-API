from rq import Worker

from app.cache.redis import get_redis

if __name__ == "__main__":
    Worker(["evaluations"], connection=get_redis()).work()
