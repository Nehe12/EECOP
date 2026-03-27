from app.extensions import db
from datetime import datetime
from .ModelBase import BaseModel
class Pago(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey("alumno.id"))
    venta_id = db.Column(db.Integer, db.ForeignKey("venta.id"), nullable=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    monto = db.Column(db.Float)
    movimiento_id = db.Column(db.Integer, db.ForeignKey("movimiento_dinero.id"))
    metodo_pago = db.Column(db.String(20)) 