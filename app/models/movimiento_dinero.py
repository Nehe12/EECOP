from app.extensions import db
from datetime import datetime
from .ModelBase import BaseModel
class MovimientoDinero(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey('alumno.id'), nullable=True)  # Puede ser NULL si es pago general
    venta_id = db.Column(db.Integer, db.ForeignKey('venta.id'), nullable=True)     # Referencia a la venta
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    tipo_movimiento = db.Column(db.String(50))  # ingreso y egreso
    total = db.Column(db.Numeric(10, 2))
    descripcion = db.Column(db.String(255))
    
    
    # este solo sea para
    # Venta (efectivo)
    # Pago (abonos)