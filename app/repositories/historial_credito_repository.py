from app.models.HistorialCredito import HistorialCredito
from app.models.credito import Credito
from app.extensions import db
def insertar_historial(data):
    try:
        historial = HistorialCredito(
                credito_id=data["credito_id"],
                tipo=data["tipo"],
                monto=data["monto"],
                fecha=data["fecha"],
                venta_id=data["venta_id"],
                pago_id=data["pago_id"]
        )
        db.session.add(historial)
        return historial
    except Exception as e:
        raise e
    
def calcular_saldo(alumno_id):
    from sqlalchemy import func, case
    try:
        credito = Credito.query.filter_by(alumno_id=alumno_id, activo=True).first()
        if not credito:
            return 0
        saldo_disponible = (
                HistorialCredito.query
                # .join(Credito,HistorialCredito.credito_id == Credito.id)
                .with_entities(
                    func.coalesce(
                        func.sum(
                            case(
                                (HistorialCredito.tipo == "cargo", HistorialCredito.monto),
                                (HistorialCredito.tipo == "abono", - HistorialCredito.monto),
                                else_=0
                            )
                        ),
                        0
                    ).label("saldo")
                )
                .filter(HistorialCredito.credito_id == credito.id)
                # .filter(Credito.activo == True)
                .scalar()
            )
        print("--")
        print(saldo_disponible)
        saldo = float(credito.monto) - float(saldo_disponible)
        print(saldo)
        return saldo
    except Exception as e:
        raise e
    

def calcular_saldo_many_credits(alumno_id):
    from sqlalchemy import func, case
    
    # obtener todos los créditos activos del alumno
    creditos_activos = Credito.query.filter_by(alumno_id=alumno_id, activo=True).all()
    credito_ids = [c.id for c in creditos_activos]
    
    if not credito_ids:
        return 0  # no hay crédito activo
    
    saldo = (
        HistorialCredito.query
        .with_entities(
            func.coalesce(
                func.sum(
                    case(
                        (HistorialCredito.tipo == "cargo", HistorialCredito.monto),
                        (HistorialCredito.tipo == "abono", -HistorialCredito.monto),
                        else_=0
                    )
                ),
                0
            ).label("saldo")
        )
        .filter(HistorialCredito.credito_id.in_(credito_ids))
        .scalar()
    )
    return saldo