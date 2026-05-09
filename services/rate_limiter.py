from redis_client import client

RATE_LIMIT = 5
WINDOW = 60


def check_rate_limit(user_id: str):

    key = f"user:{user_id}"

    count = client.incr(key)

    if count == 1:
        client.expire(key, WINDOW)

    if count > RATE_LIMIT:

        return {
            "allowed": False,
            "count": count
        }

    return {
        "allowed": True,
        "count": count
    }