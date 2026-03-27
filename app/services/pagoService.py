from app.models.alumno import Alumno
from app.models.venta import Venta
from app.extensions import db
from app.repositories.pago_repository import PagoRepository 
from app.repositories.movimiento_dinero_repository import insertar_movimiento_return
from app.repositories.historial_credito_repository import insertar_historial
from app.repositories.venta_repository import validar_ventas
from datetime import datetime
from app.utils.helpers import calcular_saldo_alumno
from app.repositories.movimiento_dinero_repository import insert_movimiento
from app.repositories.detallepago_repository import insert_detalle_pago

class PagoService:
    def registrar_pago_credito(alumno_id, monto, metodo_pago,venta_ids):
        try:
           
                
            saldo = calcular_saldo_alumno(alumno_id)

            if monto <= 0:
                raise Exception("El monto debe ser mayor a 0")

            if saldo <= 0:
                raise Exception("El alumno no tiene deuda pendiente")

            venta = Venta.query.get(venta_ids)
            
            if venta.saldo_pendiente <= 0:
                raise Exception("La venta ya está pagada")
            if monto > venta.saldo_pendiente:
                raise Exception(f"El monto excede el saldo de la venta (${venta.saldo_pendiente})")
            
            ventas_map = validar_ventas(venta_ids, alumno_id)
            monto_restante = monto
            pagos_realizados = []

            for vid in venta_ids:
                venta = ventas_map[vid]
                if venta.saldo_pendiente <= 0:
                    continue
                pago_venta = min(monto_restante, venta.saldo_pendiente)
                # Registrar Pago
                data_pago={
                    "alumno_id": alumno_id,
                    "fecha": datetime.utcnow(),
                    "monto": monto,
                    "movimiento_id": None,
                    "metodo_pago": metodo_pago,
                    "venta_id":venta.id,
                }
                pago = PagoRepository.insertar_pago(data_pago)
                venta.saldo_pendiente -= pago_venta
                
                # Registrar detalle de pago
                data_detalle_pago={
                    "pago_id": alumno_id,
                    "venta_id": datetime.utcnow(),
                    "monto_aplicado": monto,
                }
                insert_detalle_pago(data_detalle_pago)
                
                # Regisrar credito
                data_h_credito = {
                    "alumno_id":alumno_id,
                    "tipo":"abono",
                    "monto":monto,
                    "fecha":datetime.utcnow(),
                    "venta_id":venta.id,
                    "pago_id":pago.id
                }
                historial = insertar_historial(data_h_credito)
                
                # Registrar movimiento
                data_m ={
                    "alumno_id": alumno_id,
                    "venta_id": venta.id,
                    "fecha": datetime.utcnow(),
                    "tipo_movimiento": 'ingreso',
                    "total": monto,
                    "descripcion": f"Pago de crédito venta{venta.id}"
                }
                movimiento = insert_movimiento(data_m)
                
                pago.movimiento_id = movimiento.id
                pagos_realizados.append({
                    "venta_id": venta.id,   
                    "pago_id": pago.id,
                    "monto_pagado": pago_venta
                })
                monto_restante -= pago_venta
                if monto_restante <= 0:
                    break
                
            db.session.commit()

            return pagos_realizados
        except Exception as e:
            db.session.rollback()
            raise e
    
    
    