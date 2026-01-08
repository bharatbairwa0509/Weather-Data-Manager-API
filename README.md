# Weather Data Manager API

## 1️⃣ Problem Understanding & Assumptions

### Problem Understanding

This project implements a RESTful API using **FastAPI** and **PostgreSQL** that manages weather data for cities. The API acts as a bridge between a local PostgreSQL database and an **external weather service (OpenWeatherMap API)**. It demonstrates CRUD operations, strict validation, external API integration, error handling, and testing.

### Use Case

**Weather Data Manager**: A backend service where a user can request weather data for a city. The service fetches live weather data from an external API, stores it in a database, and allows users to read, update, or delete the stored records.

### Assumptions (Mandatory)

* No user authentication is required (out of scope for this assessment).
* The external weather API may occasionally fail or be unavailable.
* City names provided by users are simple strings (no geolocation handling).
* PostgreSQL is available locally during development.
* The application is single-tenant and intended for demonstration purposes.

---

## 2️⃣ Design Decisions

### Database Schema

**Table: weather**

* `id` (Primary Key)
* `city` (String, required)
* `temperature` (Integer)
* `description` (String)
* `created_at` (Timestamp)

This schema is intentionally minimal to keep the project simple while still demonstrating relational persistence.

### Project Structure

The project follows a **layered architecture**:

* `routes.py` → API layer
* `schemas.py` → Validation layer
* `crud.py` → Database logic
* `models.py` → ORM models
* `weather_api.py` → External API integration
* `database.py` → DB connection and session management

This separation improves readability, testability, and maintainability.

### Validation Logic

* All request and response payloads use **Pydantic models**.
* Separate schemas are used for create, update, and response operations.
* This prevents invalid or unintended data from entering the system.

### External API Design

* OpenWeatherMap API is used as the external service.
* API key is stored in environment variables.
* Network timeouts and non-200 responses are handled gracefully.

---

## 3️⃣ Solution Approach (Data Flow)

1. Client sends a request to the FastAPI endpoint.
2. Request data is validated using Pydantic.
3. For POST requests, the service fetches live weather data from OpenWeatherMap.
4. Weather data is saved to PostgreSQL using SQLAlchemy.
5. Database records are returned as validated response models.

---

## 4️⃣ Error Handling Strategy

* **Database Errors**: Handled using a global FastAPI exception handler for `SQLAlchemyError`.
* **External API Failures**: Handled using explicit HTTP 503 responses.
* **Missing Records**: Returns HTTP 404 errors.

This ensures consistent and user-friendly error responses.

---

## 5️⃣ How to Run the Project

### Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file:

```
DATABASE_URL=postgresql://user:password@localhost:5432/weather_db
WEATHER_API_KEY=your_api_key_here
```

### Run Server

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 6️⃣ How to Use the API (Swagger UI)

Once the server is running, FastAPI automatically provides interactive API documentation using **Swagger UI**.

### 🔹 Step 1: Run the Server

```bash
uvicorn app.main:app --reload
```

You should see output similar to:

```
Uvicorn running on http://127.0.0.1:8000
```

### 🔹 Step 2: Open Swagger UI

Open your browser and go to:

```
http://127.0.0.1:8000/docs
```

This page shows **all available API endpoints**, their request bodies, and responses.

### 🔹 Step 3: Use the Endpoints

You can interact with the API directly from Swagger UI:

1. **POST /weather**

   * Click the endpoint
   * Click **Try it out**
   * Enter a city name (e.g. `London`)
   * Click **Execute**
   * This fetches live weather data from the external API and saves it to PostgreSQL

2. **GET /weather/{id}**

   * Provide the weather record ID
   * Returns the stored weather data

3. **PUT /weather/{id}**

   * Update temperature and description
   * Modifies an existing database record

4. **DELETE /weather/{id}**

   * Deletes the weather record from the database

Swagger UI makes it easy to test and understand the API without using external tools like Postman.

---

## 7️⃣ API Endpoints

| Method | Endpoint        | Description                              |
| ------ | --------------- | ---------------------------------------- |
| POST   | `/weather`      | Fetch weather from external API and save |
| GET    | `/weather/{id}` | Retrieve weather record                  |
| PUT    | `/weather/{id}` | Update weather record                    |
| DELETE | `/weather/{id}` | Delete weather record                    |

---

## 7️⃣ Testing

Tests are written using **Pytest** and **FastAPI TestClient**.

* External API calls are mocked using `monkeypatch`.
* Tests verify correct status codes and response payloads.

Run tests:

```bash
pytest
```

---

## 8️⃣ Summary

This project demonstrates:

* Clean backend architecture
* External API integration
* Database persistence
* Robust validation and error handling
* Automated testing

It satisfies all requirements of the Python Backend Engineer Take Home Assessment.
