# Lancaster AI Study Companion

This project is a small FastAPI-based backend service that uses a free HuggingFace LLM to enhance the Lancaster student journey. It provides personalised study plans for students based on their programme, workload, and mood.

## Features

- `GET /health` – simple health check.
- `POST /feature` – AI-powered feature that:
  - Accepts JSON describing the student's context.
  - Calls a HuggingFace text-generation model.
  - Returns a structured JSON response with a suggested study plan.
- Auto-generated OpenAPI/Swagger docs at `/docs`.
- Basic error handling with clear HTTP error responses.
- Simple logging, token-based authentication, rate limiting, and SQLite persistence (stretch goals).
- At least one unit test for core logic (prompt building).

## How it uses AI and improves the student journey (~250 words)

The Lancaster AI Study Companion is designed to act like a lightweight academic mentor for Lancaster students. It exposes a single AI-enhanced feature endpoint, `/feature`, which accepts a student's programme, current workload, and mood as JSON. Using this information, the service constructs a tailored prompt and sends it to a free large language model hosted on HuggingFace (e.g. Zephyr-7B).

The model generates a concise, student-friendly study plan. Instead of generic advice, the plan is grounded in the student’s context: what they are studying, how busy they are, and how they feel. The output is returned as structured JSON, making it easy to integrate into dashboards, portals, or chat-style interfaces.

This improves the student journey by lowering the barrier to getting study guidance. Students do not need to wait for appointments or office hours; they can quickly obtain a plan that helps them structure their week, break down workload, and feel less overwhelmed. The backend also logs requests and responses in SQLite, which could later be used to understand common pain points and refine support services.

Token-based authentication and simple rate limiting make the service safe to expose to trusted front-ends, while FastAPI’s built-in OpenAPI/Swagger documentation makes it easy for developers to understand and experiment with the API. Overall, the service is small, focused, and achievable within a few hours, but still demonstrates thoughtful use of AI to support students.

## Running locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# Edit .env and add your real HF_API_KEY (from huggingface.co)

uvicorn app.main:app --reload