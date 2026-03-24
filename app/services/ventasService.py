from app.models.producto import Producto
from flask_login import current_user,login_required
import app.repositories.venta_repository as VRepository
import app.repositories.detalle_venta_repository as DTRepository
import app.repositories.movimiento_dinero_repository as MRepository
from app.extensions import db;
from flask import jsonify

# @login_required
def registros_venta(fecha,alumno_id,total,tipo_pago,productos_dict):
     try:
        datav ={
                "fecha": fecha, 
                "usuario_id":current_user.id,
                "alumno_id": alumno_id,
                "total": total,
                "tipo_pago": tipo_pago,
            }
        venta = VRepository.insertar_venta(datav)
        
        DTRepository.insertar_detalle_venta(venta.id,productos_dict)
        
        tipo_mov = {
            "credito": "venta_credito",
            "efectivo": "efectivo",
            "debito": "debito"
        }.get(tipo_pago.lower(), "efectivo")
        
        datam ={
            "alumno_id": alumno_id,
            "venta_id": venta.id,
            "fecha": fecha,
            "tipo_movimiento": tipo_mov,
            "total": total,
            "descripcion": f"Venta {tipo_pago} - ID {venta.id}"
        }
        MRepository.insert_movimiento(datam)
        
        db.session.commit()
        print(f"{venta}")
        type(venta)
        return venta
     except Exception as e:
         db.session.rollback()
         raise e
        

def get_ventas():
    try:
        ventas = VRepository.get_ventas()
        return ventas
    except Exception as e:
        return e

def get_ventas_paginate(page,per_page):
    try:
        ventas_pagination = VRepository.get_ventas_paginate(page,per_page)
        return {
            "ventas": [serialize_venta(v) for v in ventas_pagination.items],
            "total": ventas_pagination.total,
            "pages": ventas_pagination.pages,
            "current_page": ventas_pagination.page
                }
    except Exception as e:
        return e
    
def serialize_venta(v):
    return {
        "username": v.username,
        "nombre": v.nombre,
        "tipo_pago": v.tipo_pago,
        "total": v.total,
        "fecha": v.fecha.strftime("%Y-%m-%d"),
        "id": v.id,
        "estado":v.estado
    }
    
@login_required
def get_detalle_venta(venta_id):
    return VRepository.get_detalle_venta(venta_id)

@login_required
def insertar_detalle_venta(venta_id,productos_dict):
    return VRepository.insertar_detalle_venta(venta_id,productos_dict)

@login_required
def insert_movimiento(data):
      return VRepository.insert_movimiento(data)
  
def delete_venta(id,motivo_cancelacion):
    venta_row = VRepository.delete_venta(id,motivo_cancelacion)
    venta = venta_row.id
    print(f"Debugger{venta}")
    
    db.session.commit()
    return jsonify({
        "status":"success",
        "venta":venta
    })