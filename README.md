# FastAPI Starter Template

A clean, production-ready, asynchronous FastAPI starter template. It comes pre-configured with PostgreSQL (via Neon or any PostgreSQL instance), SQLAlchemy 2.0 (async), Alembic migrations, and Pydantic Settings.

## 🚀 Key Features

* **FastAPI**: Fully asynchronous endpoints, interactive Swagger/OpenAPI docs (`/docs`).
* **SQLAlchemy 2.0**: Modern async database queries and type-safe model mappings.
* **Alembic**: Pre-configured database migration environment.
* **Pydantic v2 Settings**: Secure, validate, and parse configuration automatically from `.env` files.
* **CORS Middleware**: Pre-configured for seamless integration with frontend frameworks (like Next.js).
* **Modern Lifespan Management**: Handles clean startup/shutdown hooks for database connection pooling.

---

## 🛠️ Quick Start

Follow these steps to get the API running locally in less than 2 minutes.

### 1. Clone the repository & Navigate
```bash
git clone <your-repository-url>
cd fastapi-starter
```

### 2. Setup Virtual Environment
```bash
uv venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
uv pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the template `.env` file and replace the `DATABASE_URL` with your database connection string (supporting `postgresql+asyncpg` for async capabilities):
```bash
cp .env.example .env
```

### 5. Run Database Migrations
If you've defined your models under `app/models/`, register them in `app/models/__init__.py`, then generate and run migrations:
```bash
# Generate the migration script
alembic revision --autogenerate -m "initial_migration"

# Apply migrations to the database
alembic upgrade head
```

### 6. Start the Development Server
Run the FastAPI development server:
```bash
uvicorn app.main:app --reload
```
Once running, you can access:
* **API Home**: [http://localhost:8000/](http://localhost:8000/)
* **Interactive OpenAPI Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 📂 Project Structure

```text
fastapi-starter/
├── alembic/              # Alembic migration environment and version files
├── app/
│   ├── api/
│   │   └── v1/           # API version 1 route handlers
│   ├── core/
│   │   ├── config.py     # Pydantic environment configuration
│   │   └── database.py   # Database async engine, session, and declarative base
│   ├── crud/             # Database CRUD helper functions
│   ├── models/           # SQLAlchemy database models
│   ├── schemas/          # Pydantic schemas (request/response validation)
│   └── main.py           # FastAPI app instance and router registration
├── .env.example          # Environment variables template
├── alembic.ini           # Alembic configuration
└── requirements.txt      # Python dependencies
```
