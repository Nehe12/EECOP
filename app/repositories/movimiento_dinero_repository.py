from app.extensions import db
from app.models.movimiento_dinero import MovimientoDinero
def insert_movimiento(data):
     try:   
        movimiento = MovimientoDinero(
            alumno_id=data["alumno_id"],
            venta_id=data["venta_id"],
            fecha=data["fecha"],
            tipo_movimiento=data["tipo_movimiento"],
            total=data["total"],
            descripcion=data["descripcion"]
        )
        db.session.add(movimiento)
     except Exception as e:
      db.session.rollback()
      raise e