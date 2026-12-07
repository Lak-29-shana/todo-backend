
# Todo Management Backend API

## 1. Project Overview

The Todo Management Backend is a RESTful API developed using Python and FastAPI.

It allows users to create, retrieve, update, delete, search, filter, and manage Todo tasks.

## 2. Technologies Used

- Python 3.11
- FastAPI
- SQLAlchemy
- Pydantic
- MySQL
- PyMySQL
- Alembic
- Swagger / OpenAPI
- Uvicorn

## 3. Project Structure

```text
todo_backend/
│
├── app/
│   ├── modules/
│   │   └── todos/
│   │       ├── controller.py
│   │       ├── service.py
│   │       ├── repository.py
│   │       ├── models.py
│   │       └── schemas.py
│   │
│   ├── database/
│   │   └── connection.py
│   │
│   └── main.py
│
├── alembic/
├── .env
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## 4. Installation

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate into the project:

```bash
cd todo_backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Database Configuration

Create a MySQL database:

```sql
CREATE DATABASE todo_db;
```

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=todo_db
```

Replace `your_password` with your own MySQL password.

## 6. Database Migrations

Apply migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

## 7. Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

## 8. API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /todos/ | Create a Todo |
| GET | /todos/ | Get all Todos |
| GET | /todos/{todo_id} | Get Todo by ID |
| PUT | /todos/{todo_id} | Update a Todo |
| DELETE | /todos/{todo_id} | Delete a Todo |
| PATCH | /todos/{todo_id}/complete | Mark as completed |
| PATCH | /todos/{todo_id}/incomplete | Mark as incomplete |

### Filtering and Search

Example:

```text
GET /todos/?status=pending
GET /todos/?priority=high
GET /todos/?search=Python
```

### Pagination

Example:

```text
GET /todos/?page=1&limit=10
```

Filtering, search, and pagination can also be combined.

## 10. Security Notes

- Never commit `.env` to GitHub.
- Keep database credentials private.
- Use `.gitignore` to exclude sensitive files.
