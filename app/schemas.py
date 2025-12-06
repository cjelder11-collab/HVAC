# app/schemas.py
from pydantic import BaseModel
from typing import Optional

class EquationBase(BaseModel):
    name: str
    formula: str
    expression: Optional[str] = None
    description: Optional[str] = None

class EquationCreate(EquationBase):
    pass

class Equation(EquationBase):
    id: int
    class Config:
        orm_mode = True
