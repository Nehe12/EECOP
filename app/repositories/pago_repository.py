from app.models.pago import Pago
from app.extensions import db

class PagoRepository:
    def insertar_pago(data):
        try:
            pago = Pago(
                alumno_id=data["alumno_id"],
                fecha=data["fecha"],
                monto=data["monto"],
                movimiento_id=data["movimiento_id"],
                metodo_pago=data["metodo_pago"]
            )

            db.session.add(pago)
            db.session.flush()

            return pago
        except Exception as e:
            raise e