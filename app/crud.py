# app/crud.py
from sqlalchemy.orm import Session
from app import models, schemas

def get_equations(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Equation).offset(skip).limit(limit).all()

def get_equation(db: Session, eq_id: int):
    return db.query(models.Equation).filter(models.Equation.id == eq_id).first()

def create_equation(db: Session, eq: schemas.EquationCreate):
    db_eq = models.Equation(
        name=eq.name,
        formula=eq.formula,
        expression=eq.expression,
        description=eq.description
    )
    db.add(db_eq)
    db.commit()
    db.refresh(db_eq)
    return db_eq
