# Django Celery Data Pipeline

Asynchronous data-processing backend built with **Django, Django REST Framework, Celery, Redis, PostgreSQL, Pandas, and Docker**.

## Features
- REST API to upload/submit record batches
- Celery background tasks for validation, transformation, and aggregation
- Redis as Celery broker/result backend
- PostgreSQL storage for processed records and job status
- Pandas-based data cleaning and summary generation
- Docker Compose for Django + Celery worker + Redis + PostgreSQL
- PyTest/unit tests for pipeline logic

## Tech Stack
Python, Django, DRF, Celery, Redis, PostgreSQL, Pandas, Docker, PyTest

## Run Locally
```bash
docker compose up --build
# API: http://localhost:8000/api/jobs/
```

## What This Demonstrates
Event-driven/background processing, REST API design, data validation and transformation, caching/queueing with Redis, containerized deployment, and production-style job tracking — matching enterprise ERP and fintech data workflows.
