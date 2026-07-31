from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from typing import List
import crud
import models
import schemas

# Task 5 - Import Here

# ------------------------------

app = FastAPI()


@app.get("/")
async def docs_redirect():
    response = RedirectResponse(url='/docs')
    return response

# Task 5 - Code here

# ------------------------------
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