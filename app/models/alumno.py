from app.extensions import db
from .ModelBase import BaseModel
class Alumno(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    padre_id = db.Column(db.Integer, db.ForeignKey('padre.id'), nullable=True)
    nombre = db.Column(db.String(100))
    grado = db.Column(db.String(50))
    # saldo = db.Column(db.Float, default=0.0)
    limite_credito = db.Column(db.Float, default=0.0)
    
    # creditos = db.relationship('HistorialCredito', backref='alumno', lazy=True)
    ventas = db.relationship('Venta', backref='alumno', lazy=True)
    pagos = db.relationship('Pago', backref='alumno', lazy=True)