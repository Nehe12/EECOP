from app.extensions import db
from datetime import datetime
from .ModelBase import BaseModel
class Pago(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey("alumno.id"))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    monto = db.Column(db.Float)