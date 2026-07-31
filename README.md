# AuthFlow

AuthFlow is a lightweight REST API for user management built with [FastAPI](https://fastapi.tiangolo.com/) and [SQLAlchemy](https://www.sqlalchemy.org/). It provides endpoints to create, list, and retrieve users, using SQLite as the default database.

## Features

- Create a new user
- List all users (with pagination)
- Get a user by ID
- Get a user by email
- Update an existing user by email
- Delete a user by ID
- Interactive API documentation via Swagger UI

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Project Structure

```
authflow/
├── main.py          # FastAPI application and route handlers
├── crud.py          # Database CRUD operations
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic request/response models
├── database.py      # Database engine and session setup
├── sql_app.db       # SQLite database file (created automatically)
└── README.md        # Project documentation
```

## Setup

1. **Create and activate a virtual environment (recommended):**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install the required dependencies:**

   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic
   ```

3. **Run the application:**

   ```bash
   uvicorn main:app --host=0.0.0.0 --port=8000 --reload
   ```

4. **Open the interactive API documentation:**

   - Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
   - ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

The SQLite database file `sql_app.db` is created automatically when the app starts.

## API Endpoints

| Method | Endpoint                       | Description                        |
|--------|--------------------------------|------------------------------------|
| GET    | `/`                            | Redirects to Swagger UI            |
| GET    | `/users/`                      | List all users with pagination     |
| POST   | `/users/`                      | Create a new user                  |
| GET    | `/users/{user_id}`             | Retrieve a user by ID              |
| GET    | `/users/email/{user_email}`    | Retrieve a user by email address   |
| PUT    | `/users/`                      | Update an existing user by email   |
| DELETE | `/users/{user_id}`             | Delete a user by ID                |

## Testing Endpoints with curl

Make sure the server is running (`uvicorn main:app --reload`) before running the commands below.

### 1. Create a new user

```bash
curl -X 'POST' \
  'http://localhost:8000/users/' \
  -H 'Content-Type: application/json' \
  -d '{
    "email": "alice@example.com",
    "username": "alice",
    "first_name": "Alice",
    "last_name": "Smith",
    "gender": "female",
    "country": "USA",
    "isActive": true,
    "password": "secret123"
  }'
```

### 2. List all users

```bash
curl -X 'GET' 'http://localhost:8000/users/'
```

With pagination:

```bash
curl -X 'GET' 'http://localhost:8000/users/?skip=0&limit=10'
```

### 3. Get a user by ID

Replace `1` with the actual user ID returned from the list or create request.

```bash
curl -X 'GET' 'http://localhost:8000/users/1'
```

### 4. Get a user by email

```bash
curl -X 'GET' 'http://localhost:8000/users/email/alice@example.com'
```

### 5. Update an existing user

This endpoint looks up the user by `email` and updates all fields sent in the request body.

```bash
curl -X 'PUT' \
  'http://localhost:8000/users/' \
  -H 'Content-Type: application/json' \
  -d '{
    "email": "alice@example.com",
    "username": "alice_smith",
    "first_name": "Alice",
    "last_name": "Smith-Jones",
    "gender": "female",
    "country": "Canada",
    "isActive": true,
    "password": "newsecret123"
  }'
```

### 6. Delete a user by ID

Replace `1` with the actual user ID you want to delete.

```bash
curl -X 'DELETE' 'http://localhost:8000/users/1'
```

## Notes

- Passwords are stored with a placeholder hash (`hash(password)`). Replace this with a proper hashing mechanism (e.g., `passlib` with bcrypt) before using in production.
- The `User` response model excludes the `password` field from API responses.

## License

This project is for educational purposes.
