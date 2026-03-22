from app.extensions import db
from .ModelBase import BaseModel
class Padre(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(20))