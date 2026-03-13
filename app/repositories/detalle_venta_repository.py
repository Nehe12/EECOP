from app.models.producto import Producto
from app.models.venta import Venta
from app.models.detalle_venta import DetalleVenta
from app.extensions import db

def insertar_detalle_venta(venta_id,productos_dict):
    try:
        if not productos_dict:
                raise ValueError("No se proporcionaron productos para la venta")
        ids= [int(k) for k in productos_dict.keys()]

        productos = Producto.query.with_entities(Producto.id, Producto.precio)\
        .filter(Producto.id.in_(ids)).all()
        detalles = [
            {
                "venta_id": venta_id,
                "producto_id": prod_id,
                "cantidad": productos_dict[str(prod_id)]["cantidad"],
                "precio_unitario": precio,
                "subtotal": precio * productos_dict[str(prod_id)]["cantidad"]
            }
            for prod_id,precio  in productos
        ]
        db.session.bulk_insert_mappings(DetalleVenta, detalles)
        # db.session.commit()
        return productos
    except Exception as e:
        db.session.rollback()
        raise e
def get_detalle_venta(venta_id):
    try:
        detalle_venta = (Venta.query
                         .join(DetalleVenta,Venta.id == DetalleVenta.venta_id)
                         .join(Producto,DetalleVenta.producto_id == Producto.id)
                         .with_entities(
                             Producto.nombre,
                             DetalleVenta.cantidad,
                             DetalleVenta.subtotal
                         )
                         .where(DetalleVenta.venta_id == venta_id)
                         .all()
                         )
        detalle = [
            {"producto": p, "cantidad": c, "precio": pr}
            for p, c, pr in detalle_venta
        ]
        return detalle
    except Exception as e:
        return e
    