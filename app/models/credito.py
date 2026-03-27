from .ModelBase import BaseModel
from datetime import datetime
from app.extensions import db
class Credito(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey('alumno.id'), nullable=False)
    monto = db.Column(db.Numeric(10,2), nullable=False)
    fecha_asignacion = db.Column(db.DateTime, default=datetime.utcnow)
    periodo = db.Column(db.String(7))  # por ejemplo: "2026-03" para crédito mensual
    activo = db.Column(db.Boolean, default=True)

    alumno = db.relationship("Alumno", backref="credito")