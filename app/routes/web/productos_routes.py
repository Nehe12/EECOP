from flask import Blueprint,render_template,jsonify
from flask_login import login_required
import app.controllers.ProductoController as PController

productos = Blueprint("productos",__name__,url_prefix="/productos")
@productos.route("/",methods=["GET"])
@login_required
def all_productos():
    try:
        return PController.get_all_productos()
    except Exception as e:
        return f"error: {str(e)}", 500 
    
@productos.route("/<int:id>",methods=["GET"])
@login_required
def show_producto(id):
    # return str(id)
    try:
        producto = PController.get_product(id)
        return jsonify({
            "status":"success",
            "producto" : producto
        }),200
    except Exception as e:
        raise e