from flask_login import login_required,current_user
from app.decorators import role_required
from app.models.producto import Producto

@login_required
def get_all_products():
    try:
        productos_row = Producto.query.filter_by(activo=True).order_by(Producto.id).all()
        # productos = (
        #     {"id":p.id,"nombre":p.nombre,"precio":p.precio}
        #     for p in productos_row
        #     )
        return productos_row
    except Exception as e:
        return e