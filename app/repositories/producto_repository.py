from app.models.producto import Producto
from app.extensions import db
from sqlalchemy import update
class ProductoRepository:
    def get_products():
        try:
            # productos = Producto.query.filter_by(activo=True).order_by(Producto.id).all() 
            productos = Producto.query.order_by(Producto.id).all() 
            return productos
        except Exception as e:
            raise e
        
    def get_producto(id):
        try:
            if not isinstance(id,list):
                id = [id]
            productos = Producto.query.filter(Producto.id.in_(id)).all()
            return productos
        except Exception as e:
            raise e

    def update_producto(data):
        try:
            producto = Producto.query.get(data['id'])
            if not producto:
                return None
            producto.precio = data['precio']
            producto.activo = data['activo']
            return producto
        except Exception as e:
            raise e