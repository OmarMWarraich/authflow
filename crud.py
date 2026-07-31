from sqlalchemy.orm import Session
from sqlalchemy import update
import models, schemas

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

# Task 8 - Code Here

# ------------------------------
# Task 9 - Code Here

# ------------------------------
# Task 10 - Code Here

# ------------------------------
# Task 11 - Code Here

# ------------------------------