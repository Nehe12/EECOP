from app.models.PagoDetalle import PagoDetalle
from app.extensions import db
def insert_detalle_pago(data):
    try:
        historial = PagoDetalle(
                pago_id=data["pago_id"],
                venta_id=data["venta_id"],
                monto_aplicado=data["monto_aplicado"]
        )
        db.session.add(historial)
        return historial
    except Exception as e:
        raise e