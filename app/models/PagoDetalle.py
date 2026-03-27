from app.extensions import db
from .ModelBase import BaseModel
class PagoDetalle(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    pago_id = db.Column(db.Integer, db.ForeignKey("pago.id"))
    venta_id = db.Column(db.Integer, db.ForeignKey("venta.id"))
    monto_aplicado = db.Column(db.Float)
    
    pago = db.relationship("Pago", backref="detalles")
    venta = db.relationship("Venta", backref="pagos_detalle")