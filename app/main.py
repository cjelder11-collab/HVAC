# app/main.py
from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import os

from app.database import SessionLocal, engine, Base
from app import models, crud, schemas

# create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def index(request: Request, db: Session = Depends(get_db)):
    eqs = crud.get_equations(db)
    return templates.TemplateResponse("index.html", {"request": request, "equations": eqs})

@app.get("/equations")
def list_equations(request: Request, db: Session = Depends(get_db)):
    eqs = crud.get_equations(db)
    return templates.TemplateResponse("equations.html", {"request": request, "equations": eqs})

@app.get("/equations/add")
def add_equation_form(request: Request):
    return templates.TemplateResponse("add_equation.html", {"request": request})

@app.post("/equations/add")
def add_equation(
    request: Request,
    name: str = Form(...),
    formula: str = Form(...),
    expression: str = Form(None),
    description: str = Form(None),
    db: Session = Depends(get_db)
):
    eq_in = schemas.EquationCreate(name=name, formula=formula, expression=expression, description=description)
    crud.create_equation(db, eq_in)
    return RedirectResponse(url="/equations", status_code=303)
