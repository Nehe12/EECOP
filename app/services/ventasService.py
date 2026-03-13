from app.models.producto import Producto
from flask_login import current_user,login_required
import app.repositories.venta_repository as VRepository

# @login_required
def get_ventas():
    return VRepository.get_ventas()

@login_required
def get_detalle_venta(venta_id):
    return VRepository.get_detalle_venta(venta_id)

@login_required
def insertar_detalle_venta(venta_id,productos_dict):
    return VRepository.insertar_detalle_venta(venta_id,productos_dict)

@login_required
def insert_movimiento(data):
      return VRepository.insert_movimiento(data)
      