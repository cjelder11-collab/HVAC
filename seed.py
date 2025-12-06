# seed.py
from app.database import SessionLocal, engine, Base
from app import models

# create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()
eqs = [
    models.Equation(name="CFM from BTU", formula="CFM = BTU / (1.08 × ΔT)", expression="cfm = btu/(1.08*dt)", description="Calculate airflow for sensible heat"),
    models.Equation(name="Sensible Heat", formula="Q = 1.08 × CFM × ΔT", expression="q = 1.08*cfm*dt"),
]

for e in eqs:
    db.add(e)
db.commit()
db.close()
print("seeded")
