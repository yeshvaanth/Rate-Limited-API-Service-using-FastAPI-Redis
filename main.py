from fastapi import FastAPI, HTTPException

from models import UserRequest
from redis_client import client
from services.rate_limiter import check_rate_limit

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Rate Limited API Service"
    }


@app.post("/request")
def request_api(user: UserRequest):

    try:

        result = check_rate_limit(user.user_id)

        if result["allowed"] == False:

            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded"
            )

        return {
            "message": "Request successful",
            "user_id": user.user_id,
            "payload": user.payload,
            "count": result["count"]
        }

    except HTTPException:
        raise

    except Exception as err:

        print(err)

        raise HTTPException(
            status_code=500,
            detail="Server error"
        )


@app.get("/stats")
def get_stats():

    try:

        keys = client.keys("user:*")

        stats = {}

        for key in keys:

            user = key.split(":")[1]

            count = client.get(key)

            stats[user] = int(count)

        return stats

    except Exception as err:

        print(err)

        raise HTTPException(
            status_code=500,
            detail="Error fetching stats"
        )