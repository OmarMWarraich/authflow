# Create a REST API with FastAPI for User Management

This tutorial will guide you through creating a simple REST API for user management using FastAPI, a modern web framework for building APIs with Python 3.7+.

## Prerequisites
Before you begin, ensure you have the following installed on your system:
- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. Create a new directory for your project and navigate into it:
```bash
mkdir authflow
cd authflow
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
```

3. Install FastAPI, Uvicorn, SQLAlchemy, and Pydantic:
```bash
pip install fastapi uvicorn sqlalchemy pydantic
```
## Project Structure
Your project structure should look like this:
```
authflow/
├── main.py
├── crud.py
├── models.py
├── schemas.py
├── database.py
├── sql_app.db
└── README.md
```
6. Configure the database connection in `database.py`:

Add the following code in the `database.py` file to set up the database connection using SQLAlchemy:

```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///sql_app.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

Run the application:
```bash
uvicorn main:app --host=0.0.0.0 --port=8000 --reload
```

Visit the interactive documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

7. Create the User model by adding the following code in `models.py`:
```python
from sqlalchemy import Boolean, Column, Integer, String
from database import Base, engine

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    first_name = Column(String)
    last_name = Column(String)
    gender = Column(String)
    country = Column(String)
    isActive = Column(Boolean)
    hashed_password = Column(String)

Base.metadata.create_all(engine)
```

8. Create a schema for the Base User in the `schemas.py` file:
```python
class UserBase(BaseModel):
    email: str
    username: str
    first_name: str
    last_name: str
    gender: str
    country: str
    isActive: bool
```

9. Create a Schema for the User class by adding the following code in `schemas.py`:
```python
class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int
    class Config:
        from_attributes = True
```

10. Add the following code in the `main.py` file to import the required modules:
```python
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, engine
```

11. Add the following code in the `main.py` file to create the database dependency:
```python
def get_db():
  db = SessionLocal()
  try:
      yield db
  finally:
      db.close()
```

## API Endpoints

The application exposes the following endpoints:

| Method | Endpoint                       | Description                        |
|--------|--------------------------------|------------------------------------|
| GET    | `/`                            | Redirects to Swagger UI            |
| GET    | `/users/`                      | List all users with pagination     |
| POST   | `/users/`                      | Create a new user                  |
| GET    | `/users/{user_id}`             | Retrieve a user by ID              |
| GET    | `/users/email/{user_email}`    | Retrieve a user by email address   |
| PUT    | `/users/`                      | Update an existing user by email   |
| DELETE | `/users/{user_id}`             | Delete a user by ID                |

## Testing with curl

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

Replace `1` with the actual user ID.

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

## Tasks

### Task 6

12. Add the following code in the `crud.py` to get users:
```python
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()
```

13. Add the following code in the `main.py` file to define the endpoint for getting users:
```python
@app.get("/users/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users
```

### Task 7

14. Add the following code in the `crud.py` to get a user by ID:
```python
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()
```

15. Add the following code in the `main.py` file to define the endpoint for getting a user by ID:
```python
@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
```

### Task 8

16. Add the following code in the `crud.py` to get users by email:
```python
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()
```

17. Add the following code in the `main.py` file to define the endpoint for getting a user by email:
```python
@app.get("/users/email/{user_email}", response_model=schemas.User)
def read_user_by_email(user_email: str, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email = user_email)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
```

### Task 9
Add the following code in the `crud.py` to create a new user:
```python
def create_user(db: Session, user: schemas.UserCreate):
    fake_hashed_password = hash(user.password)
    db_user = models.User(
        email=user.email,
        hashed_password=fake_hashed_password,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
        gender=user.gender,
        country=user.country,
        isActive=user.isActive
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
```

Add the following code in the `main.py` file to define the endpoint for creating a new user:
```python
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db=db, user=user)
```

### Task 10

Add the following code in `crud.py` to update an existing user by email:
```python
def update_user(db: Session, user: schemas.UserCreate):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    for field in user.__dict__:
        setattr(db_user, field, getattr(user, field))
    db.commit()
    db.refresh(db_user)
    return db_user
```

Add the following code in `main.py` to define the endpoint for updating a user:
```python
@app.put("/users/", response_model=schemas.User)
def update_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        return crud.update_user(db=db, user=user)
    raise HTTPException(status_code=400, detail="User not Found")
```

### Task 11

Add the following code in `crud.py` to delete a user by ID:
```python
def delete_user(db: Session, user_id: int):
    record_obj = db.query(models.User).filter(models.User.id == user_id).first()
    db.delete(record_obj)
    db.commit()
    return record_obj
```

Add the following code in `main.py` to define the endpoint for deleting a user:
```python
@app.delete("/users/{user_id}", response_model=schemas.User)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
```

## Next Steps

- Replace the placeholder `hash()` password hashing with a proper mechanism such as `passlib[bcrypt]` before using this API in production.
- Add authentication and authorization (for example, OAuth2 with JWT) to protect user data.
- Add input validation and more granular error handling for production use.