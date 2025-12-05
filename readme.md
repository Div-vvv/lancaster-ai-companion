
# 📘 Lancaster AI Study Companion

A lightweight FastAPI service that uses **Google Gemini 2.5 Flash** to generate personalised weekly study plans for Lancaster students. Designed to demonstrate clean backend structure, simple AI integration, and minimal persistence.

---

## 🚀 Features

* **GET `/health`** – basic service check
* **POST `/feature`** – AI-generated weekly study plan
* **Google Gemini 2.5 Flash** – fast, free, reliable AI
* **SQLite** – stores generated plans
* **Token-based authentication** via `X-API-Key`
* **Rate limiting** (5 requests/minute)
* **Swagger docs** available at `/docs`

---

## 🛠 Tech Stack

* FastAPI (Python)
* Google Gemini API
* SQLite
* Pydantic v2
* SlowAPI

---

## ▶️ Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your `.env` file

```
GEMINI_API_KEY=your_key_here
API_KEY_TOKEN=supersecrettoken
```

### 3. Start the server

```bash
uvicorn main:app --reload
```

Open the docs:
👉 [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🧪 Example Request

**POST `/feature`**

**Headers:**

```
X-API-Key: supersecrettoken
Content-Type: application/json
```

**Body:**

```json
{
  "programme": "MSc AI",
  "workload": "Two assignments due next week",
  "mood": "tired"
}
```

**Response:**

```json
{
  "plan": "• Monday: ...\n• Tuesday: ... "
}
```

---

## 📦 Project Structure

```
main.py
app/
  client.py
  services.py
  models.py
  config.py
  persistence.py
requirements.txt
readme.md
```



