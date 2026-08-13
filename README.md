# FMME-Software

Face Macro and Micro Emotion Software with:

- **FastAPI (Python 3.10)** as the data backend with strict request validation
- **Spring Boot (Java 17)** as a client backend with **Thymeleaf** frontend
- A small SOLID-aligned layering (controller/client/service/repository separation)

## Structure

- `/fastapi-backend`: validation-centric API for emotion data
- `/spring-client`: Spring Boot + Thymeleaf app that binds to FastAPI

## Run FastAPI backend

```bash
cd fastapi-backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run Spring client

```bash
cd spring-client
mvn spring-boot:run
```

By default, Spring calls `http://localhost:8000` (`fmme.fastapi.base-url`).
