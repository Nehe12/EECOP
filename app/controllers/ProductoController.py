from flask_login import login_required,current_user
from app.decorators import role_required
from flask import jsonify,json,request,render_template
import app.services.alumnoService as AlumnoS
from app.services.productoService import ProductoService as ProductS

class ProductoController:
    def get_all_productos():
        try:
            productos = ProductS.get_productos()
            return render_template("productos/productos.html",productos=productos)
        except Exception as e:
             return f"error: {str(e)}", 500 

    def get_product(id):
        try:
            product_row = ProductS.get_producto(id)
            producto = [p.to_dict() for p in product_row]
            return jsonify({
                "status":"success",
                "producto" : producto
            }),200
        except Exception as e:
            return f"error: {str(e)}", 500 
        
    def update_producto():
            try:
                data = request.get_json()
                id = data.get("id")
                nombre = data.get("nombre")
                precio = data.get("precio")
                activo = data.get("activo")
                # fecha_str = data.get("fecha")
                producto = ProductS.update_producto(id,nombre,precio,activo)
                print(f"Debug h {producto}")
                return jsonify({
                    'status':'success',
                    'producto':producto.to_dict()
                }),200
            except Exception as e:
                return jsonify({
                    'status':'error',
                    "message": str(e)
                }),500
            except KeyError as ke:
                return jsonify({
                    'status':'error',
                    "message": f"Falta un dato obligatorio: {str(ke)}"
                }),400

    #Get products and students
    @login_required
    def get_products_students():
        try:
            productos_row = ProductS.get_productos()
            alumno_row = AlumnoS.get_alumnos()
            return productos_row,alumno_row
        except Exception as e:
            return e