from app.models.producto import Producto
from app.models.alumno import Alumno
from app.models.credito import Credito
from app.models.HistorialCredito import HistorialCredito
from flask_login import current_user,login_required
import app.repositories.venta_repository as VRepository
import app.repositories.detalle_venta_repository as DTRepository
import app.repositories.movimiento_dinero_repository as MRepository
from app.repositories.historial_credito_repository import insertar_historial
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
                "saldo_pendiente" : total
            }
        venta = VRepository.insertar_venta(datav)
        
        DTRepository.insertar_detalle_venta(venta.id,productos_dict)
        
        # tipo_mov = {
        #     "credito": "venta_credito",
        #     "efectivo": "efectivo",
        #     "debito": "debito"
        # }.get(tipo_pago.lower(), "efectivo")
        if tipo_pago.lower() in ["efectivo", "debito","débito"]:
            datam ={
                "alumno_id": alumno_id,
                "venta_id": venta.id,
                "fecha": fecha,
                "tipo_movimiento": 'ingreso',
                "total": total,
                "descripcion": f"Venta {tipo_pago} - ID {venta.id}"
            }
            MRepository.insert_movimiento(datam)
            
        elif tipo_pago.lower() == 'credito':
            credito = Credito.query.filter_by(alumno_id=alumno_id, activo=True).first()
            data_h_credito = {
                "credito_id":credito.id,
                "tipo":"cargo",
                "monto":total,
                "fecha":fecha,
                "venta_id":venta.id,
                "pago_id": None
            }
            insertar_historial(data_h_credito)
            # historial = HistorialCredito(
            #     # alumno_id=alumno_id,
            #     credito_id=credito.id,
            #     tipo="cargo",
            #     monto=total,
            #     fecha=fecha,
            #     venta_id=venta.id
            # )
            # db.session.add(historial)
        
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
    pagado = float(v.pagado)
    total = float(v.total)
    saldo = float(v.saldo)

    if v.tipo_pago != "credito":
        estado_credito = "pagado"
    elif pagado == 0:
        estado_credito = "pendiente"
    elif pagado < total:
        estado_credito = "abonado"
    else:
        estado_credito = "pagado"
    return {
        "username": v.username,
        "nombre": v.nombre,
        "tipo_pago": v.tipo_pago,
        "total": v.total,
        "fecha": v.fecha.strftime("%Y-%m-%d"),
        "id": v.id,
        "estado":v.estado,
        "pagado": pagado,
        "saldo": saldo,
        "estado_credito": estado_credito,
        "saldo_pendiente":v.saldo_pendiente or 0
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