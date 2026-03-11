from app.models.producto import Producto
from collections import Counter
from app.models.detalle_venta import DetalleVenta
from app.models.movimiento_dinero import MovimientoDinero
from app.extensions import db
from pprint import pprint
def insertar_detalle_venta(venta_id,productos_dict):
    if not productos_dict:
            return False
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
    db.session.commit()

    return True
def insert_movimiento(data):
      try:   
        movimiento = MovimientoDinero(
            alumno_id=data["alumno_id"],
            venta_id=data["venta_id"],
            fecha=data["fecha"],
            tipo_movimiento=data["tipo_mov"],
            total=data["total"],
            descripcion=data["descripcion"]
        )
        db.session.add(movimiento)
      except Exception as e:
           return False
      