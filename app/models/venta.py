from datetime import datetime
from app.extensions import db
from .ModelBase import BaseModel

class Venta(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    alumno_id = db.Column(db.Integer, db.ForeignKey("alumno.id"))
    usuario_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    total = db.Column(db.Float)
    tipo_pago = db.Column(db.String(20))  # efectivo / credito
    estado = db.Column(db.String(20), default="activa")
    saldo_pendiente = db.Column(db.Float)
    motivo_cancelacion = db.Column(db.String(255))
    fecha_cancelacion = db.Column(db.DateTime)
    usuario_cancelacion_id = db.Column(db.Integer, db.ForeignKey("user.id"))