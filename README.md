# 📅 Event Management System (FastAPI + PostgreSQL)

A fully asynchronous **Event Management API** built with **FastAPI**, **SQLAlchemy (Async)**, and **PostgreSQL**.

Supports:

- Creating and listing events
- Registering attendees
- Preventing duplicate registrations
- Avoiding overbooking
- Timezone-aware event times
- Unit tests with `pytest` and `httpx`

---

## 📌 Features

- **Python 3.12+**
- **FastAPI** with async/await
- **PostgreSQL** with SQLAlchemy ORM
- **Pydantic v2** for request validation
- **Timezone support**
- **OpenAPI/Swagger Docs** (`/docs` or `/redoc`)
- **Automated tests** with `pytest` + `httpx`

---

## 📂 Project Structure

```
event_management/
│
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── models.py            # SQLAlchemy ORM models
│   ├── schemas.py           # Pydantic schemas
│   ├── crud.py              # Database logic
│   ├── database.py          # Async DB connection
│   ├── routes/              # API route definitions
│   ├── utils/               # Utility functions
│   └── tests/
│       └── test_events.py   # API unit tests
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/event-management-system.git
cd event-management-system
```

### 2️⃣ Create & activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🗄️ Database Setup

1. Make sure **PostgreSQL** is installed and running.
2. Create a database:
```sql
CREATE DATABASE event_management;
```
3. Update your **`app/database.py`** connection string:
```python
DATABASE_URL = "postgresql+asyncpg://username:password@localhost/event_management"
```

---

## 🚀 Running the App

### Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```

### Open your browser:
- Swagger UI → [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc → [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 📌 API Endpoints

### **1. Create Event**
```
POST /events/
```
**Request Body:**
```json
{
  "name": "Advance Python",
  "location": "Tirupati",
  "start_time": "2025-08-05T14:00:00+05:30",
  "end_time": "2025-08-05T17:00:00+05:30",
  "max_capacity": 20
}
```
**Response:**
```json
{
  "id": 1,
  "name": "Advance Python",
  "location": "Tirupati",
  "start_time": "2025-08-05T14:00:00+05:30",
  "end_time": "2025-08-05T17:00:00+05:30",
  "max_capacity": 20
}
```

---

### **2. List Events**
```
GET /events
```
**Response:**
```json
[
  {
    "id": 1,
    "name": "Advance Python",
    "location": "Tirupati",
    "start_time": "2025-08-05T14:00:00+05:30",
    "end_time": "2025-08-05T17:00:00+05:30",
    "max_capacity": 20
  }
]
```

---

### **3. Register Attendee**
```
POST /events/{event_id}/register
```
**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com"
}
```
**Response:**
```json
{
  "message": "Registration successful"
}
```

---

### **4. List Attendees**
```
GET /events/{event_id}/attendees
```
**Response:**
```json
[
  { "name": "John Doe", "email": "john@example.com" }
]
```

---

## 🧪 Running Tests

We use `pytest` + `httpx.AsyncClient` for async API testing.

### Run all tests:
```bash
pytest app/tests -v
```

### Run a single test file:
```bash
pytest app/tests/test_events.py -v
```

---

## 🧪 Example Test Code (`test_events.py`)

```python
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)

@pytest.mark.asyncio
async def test_create_event():
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/events/", json={
            "name": "Test Event",
            "location": "Test City",
            "start_time": "2025-08-05T14:00:00+05:30",
            "end_time": "2025-08-05T16:00:00+05:30",
            "max_capacity": 2
        })
    assert response.status_code == 200
    assert response.json()["name"] == "Test Event"


@pytest.mark.asyncio
async def test_list_events():
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/events")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

---

## 📖 Notes

- **Timezone handling**: All event times are stored in UTC internally but returned with timezone offsets.
- **Async operations**: All DB calls use async SQLAlchemy with `asyncpg`.
- **Validation**: Pydantic ensures that:
  - `end_time > start_time`
  - Email format is valid for attendees
- **Pagination**: Attendee list API can be extended with `?page=1&limit=10`

---
