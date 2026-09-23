 Rate Limited API Service

A lightweight backend service built with **FastAPI** and **Redis** that enforces per-user rate limiting on incoming API requests. Each user is capped at a fixed number of requests per minute, with Redis used as a fast, atomic counter store.

 Features

-  FastAPI backend with a simple, well-typed request model (Pydantic)
-  Redis-backed per-user rate limiting (max **5 requests / minute** per `user_id`)
- `/stats` endpoint to inspect live request counts per user
-  Environment-based configuration via `.env` (no hardcoded Redis credentials)
-  Clean separation of concerns — routing (`main.py`), schemas (`models.py`), Redis connection (`redis_client.py`), and rate-limiting logic (`services/rate_limiter.py`)

 Tech Stack

| Layer          | Technology         |
|----------------|---------------------|
| API framework  | FastAPI             |
| Language       | Python 3            |
| Data store     | Redis                |
| Validation     | Pydantic             |
| Config         | python-dotenv        |
| Server         | Uvicorn (ASGI)        |

 Project Structure

```
.
├── main.py                  # FastAPI app & route definitions
├── models.py                 # Pydantic request schema (UserRequest)
├── redis_client.py           # Redis connection setup (reads REDIS_URL from .env)
├── services/
│   └── rate_limiter.py       # Per-user rate limiting logic
├── .env                       # Environment variables (not committed — see below)
└── README.md
```
 Prerequisites

- Python 3.9+
- A running Redis instance (local, Docker, or a hosted service like Upstash/Redis Cloud)

 Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yeshvaanth/Rate-Limited-API-Service-using-FastAPI-Redis.git
   cd Rate-Limited-API-Service-using-FastAPI-Redis
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn redis python-dotenv
   ```
   *(Consider adding a `requirements.txt` with these pinned versions so setup is reproducible.)*

4. **Configure environment variables**

   For a hosted Redis instance (e.g. Redis Cloud, Upstash), use the connection URL provided by your service, typically in the form:
   ```env
   REDIS_URL=redis://<username>:<password>@<host>:<port>
   ```

5. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`, with interactive docs at `http://127.0.0.1:8000/docs`.

 API Reference

 `GET /`
Health check / welcome route.

**Response**
```json
{
  "message": "Rate Limited API Service"
}
```

`POST /request`
Submits a request on behalf of a user. Each call increments that user's request count in Redis; once the user exceeds the allowed limit within the current window, the API responds with `429 Too Many Requests`.

**Request Body**
```json
{
  "user_id": "yeshvaanth",
  "payload": "hello"
}
```

**Success Response — `200 OK`**
```json
{
  "message": "Request successful",
  "user_id": "yeshvaanth",
  "payload": "hello",
  "count": 3
}
```

**Rate Limited Response — `429 Too Many Requests`**
```json
{
  "detail": "Rate limit exceeded"
}
```

 `GET /stats`
Returns the current request count for every user tracked in Redis.

**Response**
```json
{
  "yeshvaanth": 3,
  "guest_user": 1
}
```

 How Rate Limiting Works

Every incoming request to `/request` is checked against a per-user counter stored in Redis under a `user:<user_id>` key. If a user's count is within the allowed threshold (5 requests per minute), the request is processed and the counter is incremented; once the threshold is exceeded within the active time window, subsequent requests are rejected with a `429` until the window resets.

Example Usage (cURL)

```bash
curl -X POST http://127.0.0.1:8000/request \
  -H "Content-Type: application/json" \
  -d '{"user_id": "yeshvaanth", "payload": "hello"}'

curl http://127.0.0.1:8000/stats
```

 Possible Improvements

- Move the rate limit (5 req/min) and window size into `.env` as configurable values
- Add a `requirements.txt` / `pyproject.toml` for reproducible installs
- Add automated tests for the rate limiter using `fakeredis`
- Add API key or token-based auth instead of a client-supplied `user_id`
- Dockerize the service with a `docker-compose.yml` that spins up both the app and Redis
