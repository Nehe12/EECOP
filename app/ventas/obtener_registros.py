from app.models.producto import Producto
from flask_login import current_user,login_required
from collections import Counter
from app.models.detalle_venta import DetalleVenta
from app.models.movimiento_dinero import MovimientoDinero
from app.models.venta import Venta
from app.models.alumno import Alumno
from app.models.user import User
from app.extensions import db

@login_required
def get_ventas():
    ventas = (Venta.query
    .join(Alumno,Venta.alumno_id == Alumno.id)
    .join(User,User.id == Venta.usuario_id)
    .with_entities(
        User.username,
        Alumno.nombre,
        Venta.tipo_pago,
        Venta.total,
        Venta.fecha,
        Venta.id
    )
    .order_by(Venta.id.desc())
    .where(Venta.usuario_id == current_user.id)
    .all()
    )
    return ventas

@login_required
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