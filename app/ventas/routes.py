from flask import Blueprint, request, redirect, url_for,render_template,session,jsonify,json
from flask_login import login_required, current_user
from app.decorators import role_required
from app.models.venta import Venta
from app.models.alumno import Alumno
from app.models.producto import Producto
from app.models.detalle_venta import DetalleVenta
from app.models.movimiento_dinero import MovimientoDinero
from app.extensions import db
from sqlalchemy import select
from datetime import datetime
from app.utils.calculos import calcular_total
from app.ventas.insertar_registros import insertar_detalle_venta,insert_movimiento
from app.ventas.obtener_registros import get_ventas,get_detalle_venta


ventas = Blueprint("ventas", __name__, url_prefix="/ventas")
# /ventas/ 
# rutas para api
@ventas.route("/api",methods=['GET'])
@login_required
@role_required("admin","vendedor")
def ventas_api():
    return 'holas'

@ventas.route("/api/detalle",methods=["GET"])
@login_required
@role_required('admin','vendedor')
def detalle_venta():
    try:
        venta_id = int(request.args.get('venta_id'))
        detalle_venta = get_detalle_venta(venta_id)
        return jsonify({
            "status":"successful",
            "detalle_venta":detalle_venta
        })
    except Exception as e:
        return jsonify({
            "status":"No se puede obtener los datos"
        })


# rutas normales 
@ventas.route("/", methods=["GET"])
@login_required
@role_required("admin","vendedor")
def get_all_products():
    # stmt = select(Venta)
    alumnos = Alumno.query.order_by(Alumno.id).all()
    productos = Producto.query.filter_by(activo=True).order_by(Producto.id).all()
    print(productos)
    print("RETURN VENTAS")
    return render_template("ventas/ventas.html",alumnos=alumnos,productos=productos)


@ventas.route("/crear", methods=["GET","POST"])
@login_required
@role_required("admin", "vendedor")
def crear_venta():
    try:    
        if request.method == "POST":
            data = request.get_json()
            # print(json.dumps(data.get("id_productos"), indent=4, ensure_ascii=False))
            fecha_str = data.get("fecha")
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
            alumno_id = data.get("alumno")
            alumno = Alumno.query.get(alumno_id)
            productos_dict =  data.get("id_productos", [])
            total = calcular_total(productos_dict)
            tipo_pago = data.get("tipo_pago")

            if tipo_pago == "credito":
                credito_disponible = alumno.limite_credito - alumno.saldo
                if total > alumno.limite_credito:
                    return jsonify({
                        "status": "error",
                        "message": f"No se puede registrar la venta. El crédito máximo permitido es {alumno.limite_credito}."
                    }), 400
                # alumno.saldo = credito_disponible

            venta = Venta(
                fecha=fecha,
                usuario_id=current_user.id,
                alumno_id=alumno_id,
                total=total,
                tipo_pago=tipo_pago
            )
            print(venta)
            db.session.add(venta)
            db.session.flush()

            insertar_detalle_venta(venta.id,productos_dict)

            if tipo_pago == "credito":
                tipo_mov = "venta_credito"
                alumno.saldo += total  # actualizar saldo del alumno
            elif tipo_pago == "efectivo":
                tipo_mov = "efectivo"
            elif tipo_pago == "debito":
                tipo_mov = "debito"

            # movimiento = MovimientoDinero(
            #     alumno_id=alumno.id ,
            #     venta_id=venta.id,
            #     fecha=fecha,
            #     tipo_movimiento=tipo_mov,
            #     total=total,
            #     descripcion=f"Venta {tipo_pago} - ID {venta.id}"
            # )
            
            data ={
                "alumno_id": alumno.id,
                "venta_id": venta.id,
                "fecha": fecha,
                "tipo_movimiento": tipo_mov,
                "total": total,
                "descripcion": f"Venta {tipo_pago} - ID {venta.id}"
            }
            insert_movimiento(data)
            db.session.commit()

            return jsonify({
                "status":"success",
                "message": "Venta registrada correctamente!",
                
            })

        alumnos = Alumno.query.all()
        return render_template("ventas/crear_ventas.html",alumnos=alumnos)
    
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 400

@ventas.route("/listar",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def show_ventas():
    ventas = get_ventas()
    # print(f"{ventas}")
    return render_template("ventas/list_ventas.html",ventas = ventas)

@ventas.route("/cancelar/<int:id>", methods=["POST"])
@login_required
@role_required("admin")
def cancelar_venta(id):

    venta = Venta.query.get_or_404(id)

    if venta.estado == "cancelada":
        return "Ya cancelada"

    venta.estado = "cancelada"
    venta.fecha_cancelacion = datetime.utcnow()
    venta.usuario_cancelacion_id = current_user.id

    if venta.tipo_pago == "credito":
        alumno = Alumno.query.get(venta.alumno_id)
        alumno.saldo -= venta.total

    db.session.commit()

    return redirect(url_for("ventas.listado"))