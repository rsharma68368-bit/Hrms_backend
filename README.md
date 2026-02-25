# HRMS Lite – Backend

REST API backend for **HRMS Lite**: Employee and Attendance management. No authentication.

- **Stack:** FastAPI (async), MongoDB (motor), Pydantic, python-dotenv  
- **Architecture:** Clean separation: routes → services → database; schemas for validation.

---

## Run locally

### 1. Create virtual environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment

Copy the example env file and set your MongoDB URL:

```bash
copy .env.example .env
# Edit .env and set MONGO_URL (and optionally DB_NAME)
```

Example `.env`:

```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=hrms_lite
```

### 4. Start the server

From the **backend** directory (so `app` is importable):

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API base: **http://localhost:8000**  
- Swagger UI: **http://localhost:8000/docs**  
- ReDoc: **http://localhost:8000/redoc**

---

## Example cURL requests

Base URL: `http://localhost:8000`

### Employees

**Create employee (201 Created)**

```bash
curl -X POST "http://localhost:8000/employees" \
  -H "Content-Type: application/json" \
  -d "{\"employee_id\": \"E001\", \"name\": \"John Doe\", \"email\": \"john@example.com\", \"department\": \"Engineering\"}"
```

**List employees (200 OK)**

```bash
curl -X GET "http://localhost:8000/employees"
```

**Delete employee by id (204 No Content)**  
Use the `id` from create/list response (MongoDB ObjectId string).

```bash
curl -X DELETE "http://localhost:8000/employees/507f1f77bcf86cd799439011"
```

### Attendance

**Create attendance (201 Created)**

```bash
curl -X POST "http://localhost:8000/attendance" \
  -H "Content-Type: application/json" \
  -d "{\"employee_id\": \"E001\", \"date\": \"2025-02-25\", \"status\": \"Present\"}"
```

Status must be `"Present"` or `"Absent"`.

**Get attendance by employee_id (200 OK)**

```bash
curl -X GET "http://localhost:8000/attendance/E001"
```

---

## API summary

| Method | Endpoint               | Description                    |
|--------|------------------------|--------------------------------|
| POST   | `/employees`           | Create employee                |
| GET    | `/employees`           | List all employees             |
| DELETE | `/employees/{id}`     | Delete employee by MongoDB id  |
| POST   | `/attendance`          | Record attendance              |
| GET    | `/attendance/{emp_id}` | List attendance for employee   |

Responses: **201** Created, **400** Bad Request (validation/duplicate), **404** Not Found.
