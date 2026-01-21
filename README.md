# Quiz Application API

A RESTful API for a Quiz Application built with FastAPI, SQLAlchemy, and PostgreSQL. This application allows you to manage questions and their associated choices.

## Features

- **Create Questions**: Add new questions along with multiple choice options.
- **Retrieve Questions**: Fetch specific questions by ID.
- **Retrieve Choices**: Get all choices associated with a specific question.
- **Database Integration**: Uses PostgreSQL for persistent storage.
- **Automatic Docs**: Interactive API documentation via Swagger UI.

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: [PostgreSQL](https://www.postgresql.org/)
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Package Manager**: [uv](https://github.com/astral-sh/uv) (supports `pip` as well)

## Prerequisites

- Python 3.14+
- PostgreSQL Server installed and running.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Set up the environment:**

    This project uses `uv` for dependency management, but you can also use standard `pip`.

    **Using uv (Recommended):**
    ```bash
    uv sync
    ```

    **Using pip:**
    ```bash
    pip install fastapi sqlalchemy psycopg2-binary uvicorn
    ```

3.  **Database Configuration:**

    - Ensure your PostgreSQL server is running.
    - Create a database named `QuizApplication`.
    - Update the `SQLALCHEMY_DATABASE_URL` in `app/database.py` if your credentials differ from the default:
      ```python
      # app/database.py
      SQLALCHEMY_DATABASE_URL = 'postgresql://<username>:<password>@localhost:5432/QuizApplication'
      ```
      *Note: The default is configured for user `postgres` with password `Admin`.*

## Running the Application

Start the server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```
*Note: Run this command from the parent directory of `app`, or adjust the import path to `main:app` if running from inside the `app` directory.*

The server will start at `http://127.0.0.1:8000`.

## API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/questions/` | Create a new question with choices. |
| `GET` | `/questions/{question_id}` | Get a specific question by its ID. |
| `GET` | `/choices/{question_id}` | Get all choices for a specific question ID. |
