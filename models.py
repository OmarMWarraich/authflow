from sqlalchemy import Boolean, Column, Integer, String
from database import Base, engine

# Task 2 - Code Here

# ------------------------------
Base.metadata.create_all(engine)