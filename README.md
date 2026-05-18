Rate Limited API Service
-------------------------------------------
A simple backend API service built using FastAPI and Redis that implements per-user rate limiting.

Features
----------------------------------------------
FastAPI backend
Redis integration
Per-user rate limiting
Maximum 5 requests per minute
Request statistics API
Environment variable configuration using .env

Tech Stack
---------------------------------------------------
Python
FastAPI
Redis


APIs
-------------------------------------------------
POST /request

Example Request:

{
  "user_id": "yeshvaanth",
  "payload": "hello"
}


GET /stats

Returns per-user request counts.



