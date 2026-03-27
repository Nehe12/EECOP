from app.decorators import role_required
from app.models.venta import Venta
from app.models.alumno import Alumno
from app.models.user import User
from app.models.pago import Pago
from app.models.detalle_venta import DetalleVenta
from app.models.movimiento_dinero import MovimientoDinero
from app.models.producto import Producto
from flask_login import current_user,login_required
from app.extensions import db
from datetime import datetime,timedelta
from sqlalchemy import func


def insertar_venta(data):
    try:
        venta = Venta(
            fecha=data["fecha"],
            usuario_id=data["usuario_id"],
            alumno_id=data["alumno_id"],
            total=data["total"],
            tipo_pago=data["tipo_pago"],
            saldo_pendiente = data["saldo_pendiente"]
        )
        db.session.add(venta)
        db.session.flush()
        return venta
    except Exception as e:
        db.session.rollback()
        raise e

def get_ventas():
    try:
        query = (Venta.query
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
        )
        if current_user.role != "admin":
            query = query.filter(Venta.usuario_id == current_user.id)
        ventas = query.all()
        print(f"Ventas {ventas}")
        return ventas
    except Exception as e:
        raise e
    
def get_ventas_paginate(page,per_page):
    try:
        pagos_subquery = (
            Pago.query
            .with_entities(
                Pago.venta_id,
                func.coalesce(func.sum(Pago.monto), 0).label("pagado")
            )
            .group_by(Pago.venta_id)
        ).subquery()
        
        query = (Venta.query
        .join(Alumno,Venta.alumno_id == Alumno.id)
        .join(User,User.id == Venta.usuario_id)
        .outerjoin(pagos_subquery,Venta.id == pagos_subquery.c.venta_id)
        .with_entities(
            User.username,
            Alumno.nombre,
            Venta.tipo_pago,
            Venta.total,
            Venta.fecha,
            Venta.id,
            Venta.estado,
            Venta.saldo_pendiente,
            func.coalesce(pagos_subquery.c.pagado,0).label("pagado"),
            (Venta.total - func.coalesce(pagos_subquery.c.pagado,0)).label("saldo")
        )
        .order_by(Venta.id.desc())
        )
        if current_user.role != "admin":
            query = query.filter(Venta.usuario_id == current_user.id, Venta.estado == "activa")
        ventas = query.paginate(page=page,per_page = per_page, error_out = False)
        # print(f"Ventas {ventas}")
        return ventas
    except Exception as e:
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
@role_required("admin")
def filter_ventas(day=None, month=None, year=None):
    try:
        query = (Venta.query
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
        )
        # Filtro por mes 
        if month and year:
            start = datetime(year,month,1)
            if month == 12:
                end = datetime(year+1,month,1)
            else:
                end =datetime(year,month+1,1)
            query = query.filter(Venta.fecha >= start,Venta.fecha < end)
        # Filtro por dia
        if day and month and year:
            start = datetime(year,month,day)
            end = start + timedelta(days=1)
            query = query.filter(Venta.fecha >= start,Venta.fecha < end)
            
        ventas = query.all()
        return ventas
    except Exception as e:
        raise e

def insertar_detalle_venta(venta_id,productos_dict):
    try:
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
        # db.session.commit()
        return productos
    except Exception as e:
        db.session.rollback()

def delete_venta(id,motivo_cancelacion):
    try:
        venta = Venta.query.get(id)
        if not venta:
            return None
        venta.estado = "inactiva"
        venta.fecha_cancelacion = datetime.now()
        venta.motivo_cancelacion = motivo_cancelacion
        venta.usuario_cancelacion_id = current_user.id
        return venta
    except Exception as e:
        raise e


def get_venta_id(ventas_id,alumno_id = 0):
    try:
        if not isinstance(ventas_id,list):
                ventas_id = [ventas_id]
        ventas = Venta.query.filter(Venta.alumno_id == alumno_id,Venta.id.in_(ventas_id)).all()
        return ventas
    except Exception as e:
        raise e
    
def validar_ventas(venta_ids, alumno_id=0):
    try:
        ventas = get_ventas(venta_ids,alumno_id)
        if len(ventas.id) != len (venta_ids):
            ids = [v.id for v in ventas]
            missing = set(venta_ids) - set(ids)
            return missing
        ventas_map = {v.id: v for v in ventas}
        return ventas_map
    except Exception as e:
        raise e
            
# def insert_movimiento(data):
#      try:   
#         movimiento = MovimientoDinero(
#             alumno_id=data["alumno_id"],
#             venta_id=data["venta_id"],
#             fecha=data["fecha"],
#             tipo_movimiento=data["tipo_mov"],
#             total=data["total"],
#             descripcion=data["descripcion"]
#         )
#         db.session.add(movimiento)
#      except Exception as e:
#       db.session.rollback()
#       return False