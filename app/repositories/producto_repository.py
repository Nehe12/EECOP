from app.models.producto import Producto
def get_products():
    try:
        productos = Producto.query.filter_by(activo=True).order_by(Producto.id).all() 
        return productos
    except Exception as e:
        error = "error"
        return e
    
def get_producto(id):
    return Producto.query.filter(Producto.id.in_(id)).all()