from flask import render_template,jsonify,request
from flask_login import login_required,current_user
from app.decorators import role_required
from datetime import datetime
import app.services.ventasService as VService
from app.services.productoService import ProductoService as ProductS
import app.services.alumnoService as AlumnoS
from app.utils.helpers import calcular_total,calcular_saldo_alumno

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
        # print(f"tipopago {tipo_pago}")
        if tipo_pago == "credito":
            credito_disponible = calcular_saldo_alumno(alumno_id)
            print(credito_disponible)
            if total > credito_disponible:
                return jsonify({
                    "status": "danger",
                    "message": f"No se puede registrar la venta. Limite de credito exedido."
                }),400
        venta = VService.registros_venta(fecha,alumno_id,total,tipo_pago,productos_dict)
        return jsonify({
                "status":"success",
                "message": "Venta registrada correctamente!",
                "venta_id": venta.id,
                
            }),200
    except KeyError as ke:
        # Datos faltantes en el JSON
        return jsonify({
            "status": "error",
            "message": f"Falta un dato obligatorio: {str(ke)}"
        }), 400

    except Exception as e:
        # Otros errores (DB, service, etc.)
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
    
def view_list_ventas():
        return render_template("ventas/list_ventas.html")
    
    
def list_ventas():
    try:
        ventas_raw = VService.get_ventas()
        print(f"Raw{ventas_raw}")
        ventas = []
        for v in ventas_raw:
            ventas.append({
                "username": v[0],
                "nombre": v[1].strip(),
                "tipo_pago": v[2],
                "total": v[3],
                "fecha": v[4].strftime("%Y-%m-%d"),
                "id": v[5]
            })
        print(f"Raw{ventas}")
        return jsonify({
                "status":"success",
                "ventas" : ventas
            }),200
    except Exception as e:
        return f"error: {str(e)}", 500 


def view_list_ventas_paginate():
        return render_template("ventas/list_ventas_paginate.html")
def list_ventas_paginate():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        ventas = VService.get_ventas_paginate(page,per_page)
        print(f"Ventas {ventas}")
        return jsonify({
                "status":"success",
                "data" : ventas
            }),200
    except Exception as e:
        return f"error: {str(e)}", 500   
    

 
def detalle_venta(venta_id):
    try:
        detalle_venta = VService.get_detalle_venta(venta_id)
        return jsonify({
            "status":"successful",
            "detalle_venta":detalle_venta
        }),200
    except Exception as e:
        return jsonify({
            "status":"No se puede obtener los datos"
        })

def delete_venta(id):
    try:
        motivo_cancelacion = request.get_json()
        print(motivo_cancelacion)
        return VService.delete_venta(id,motivo_cancelacion)
    except Exception as e:
        return f"error: {str(e)}",500   
# def get_ventas():
#     try:
#         ventas = VService.get_ventas()
#         return ventas
#     except Exception as e:
#         error = "error"
#         return e

