from flask import render_template,jsonify,request
from flask_login import login_required,current_user
from app.decorators import role_required
from datetime import datetime
import app.services.ventasService as VService
import app.services.productoService as ProductS
import app.services.alumnoService as AlumnoS
from app.utils.helpers import calcular_total

# se renderiza la vista en donde se realizara la venta
def view_ventas():
    try:
        productos = ProductS.get_productos()
        alumnos = AlumnoS.get_alumnos()
        return render_template("ventas/ventas.html",alumnos=alumnos,productos=productos)
    except Exception as e:
        error = "no se pudieron cargar los datos"
        return error

def crear_venta():
    try:
        data = request.get_json()
        fecha_str = data.get("fecha")
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        alumno_id = data.get("alumno")
        alumno = AlumnoS.get_alumno(alumno_id)
        productos_dict =  data.get("id_productos", [])
        total = calcular_total(productos_dict)
        tipo_pago = data.get("tipo_pago").lower()
        return tipo_pago
        print(f"TIPO PAGO {tipo_pago}")
        if tipo_pago == "credito":
            if total > alumno.limite_credito:
                return jsonify({
                    "status": "error",
                        "message": f"No se puede registrar la venta. El crédito máximo permitido es {alumno.limite_credito}."
                })
        return f"venta{alumno_id}"
    except Exception as e:
        return e
    
def list_ventas():
    try:
        ventas = VService.get_ventas()
        return render_template("ventas/list_ventas.html",ventas = ventas)
    except Exception as e:
        return False
    
def detalle_venta(venta_id):
    try:
        detalle_venta = VService.get_detalle_venta(venta_id)
        return jsonify({
            "status":"successful",
            "detalle_venta":detalle_venta
        })
    except Exception as e:
        return jsonify({
            "status":"No se puede obtener los datos"
        })
# def get_ventas():
#     try:
#         ventas = VService.get_ventas()
#         return ventas
#     except Exception as e:
#         error = "error"
#         return e

