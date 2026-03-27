from datetime import datetime
from app.extensions import db
from .ModelBase import BaseModel
class HistorialCredito(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(20))  # cargo / abono
    monto = db.Column(db.Float)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    credito_id = db.Column(db.Integer, db.ForeignKey("credito.id"), nullable=False)
    venta_id = db.Column(db.Integer, db.ForeignKey("venta.id"), nullable=True)
    pago_id = db.Column(db.Integer, db.ForeignKey("pago.id"), nullable=True)
    
    credito = db.relationship("Credito", backref="movimientos")