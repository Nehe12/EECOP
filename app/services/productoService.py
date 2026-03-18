from app.repositories.producto_repository import ProductoRepository as PRepository
from flask_login import login_required
from app.extensions import db

class ProductoService:
    @login_required
    def get_productos():
        try:
            return PRepository.get_products()
        except Exception as e:
            raise e

    def get_producto(id):
        try:
            product_row = PRepository.get_producto(id)
            # product_dic = [p.to_dict() for p in product_row]
            return product_row
        except Exception as e:
            raise e

    def update_producto(id,nombre,precio,activo):
        try:
            data = {
                'id':id,
                'nombre':nombre,
                'precio':precio,
                'activo':activo
            }
            producto=PRepository.update_producto(data)
            db.session.commit()
            return producto
        except Exception as e:
            raise e