from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from typing import List
import crud
import models
import schemas

from database import SessionLocal, engine

app = FastAPI()


@app.get("/")
async def docs_redirect():
    response = RedirectResponse(url='/docs')
    return response

def get_db():
  db = SessionLocal()
  try:
      yield db
  finally:
      db.close()
      
# Task 6 - Code Here

# ------------------------------
# Task 7 - Code Here

# ------------------------------
# Task 8 - Code Here

# ------------------------------
# Task 9 - Code Here

# ------------------------------
# Task 10 - Code Here

# ------------------------------
# Task 11 - Code Here

# ------------------------------