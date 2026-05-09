import redis
import os

from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True
)

try:
    client.ping()
    print("Redis connected successfully")

except Exception as err:
    print("Redis connection failed:", err)