# app/models.py
from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Equation(Base):
    __tablename__ = "equations"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    formula = Column(String(500), nullable=False)   # human-readable formula
    expression = Column(Text)                        # optional machine expression (e.g., "cfm = btu/(1.08*dt)")
    description = Column(Text)
