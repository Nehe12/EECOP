from app.extensions import db
from app.models.ModelBase import BaseModel
class Producto(BaseModel):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    precio = db.Column(db.Float)
    activo = db.Column(db.Boolean, default=True)
    # imagen = db.Column(db.String(255))

    #Esta funcion permite convertir obeetos a json
    # def to_dict(self):
    #     return {c.key: getattr(self, c.key) for c in inspect(self).mapper.column_attrs}