# Create a REST API with FastAPI for User Management

This tutorial will guide you through creating a simple REST API for user management using FastAPI, a modern web framework for building APIs with Python 3.7+.

## Prerequisites
Before you begin, ensure you have the following installed on your system:
- Python 3.7 or higher
- pip (Python package installer)
- virtualenv (optional, for creating isolated Python environments)

## Installation
1. Create a virtual environment (optional but recommended):
```bash
python -m venv env
source env/bin/activate  # On Windows use `env\Scripts\activate`
```
2. Install FastAPI and Uvicorn:
```bash
pip install fastapi uvicorn
```
3. Install Pydantic for data validation:
```bash
pip install pydantic
```
4. (Optional) Install SQLAlchemy and databases for database interactions:
```bash
pip install sqlalchemy databases
```
5. Create a new directory for your project and navigate into it:
```bash
mkdir user_management_api
cd user_management_api
```
## Project Structure
Your project structure should look like this:
```
user_management_api/
├── main.py
├── crud.py
├── models.py
├── schemas.py
├── database.py
├── sql_app.db
└── README.md
```
6. Configure the database connection in `database.py`:

Add the following code in the database.py file to set up the database connection using SQLAlchemy:

```python
SQLALCHEMY_DATABASE_URL = "sqlite:///sql_app.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

And run the following terminal command to execute the application:
```bash
uvicorn main:app --host=0.0.0.0 --reload
```

7. Create a model class by adding the following code in `models.py`:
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
        orm_mode = True
```

10. Add the following code in the `main.py` file to import the file:
```python
from database import SessionLocal, engine
```

11. Add the following code in the `main.py` file to add a new function:
```python
def get_db():
  db = SessionLocal()
  try:
      yield db
  finally:
      db.close()
```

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