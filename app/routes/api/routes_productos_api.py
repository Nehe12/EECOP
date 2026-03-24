from flask import Blueprint,request,jsonify
from flask_login import login_required
from app.decorators import role_required
from app.controllers.ProductoController import ProductoController as PC

products_api = Blueprint("api_products", __name__, url_prefix="/api/productos")

@products_api.route("/<int:id>",methods=["GET"])
@login_required
@role_required("admin")
def show_producto(id):
    try:
        return PC.get_product(id)
    except Exception as e:
        raise e

@products_api.route("/update",methods=["UPDATE"])
@login_required
@role_required("admin")
def update_producto():
        return PC.update_producto()
    # try:
    # except Exception as e:
    #     return f"error: {str(e)}", 500 
@products_api.route("/crear",methods=["POST"])
@login_required
@role_required("admin")
def crear_producto():
    return PC.crear_producto()

@products_api.route("/",methods=["GET"])
@login_required
@role_required("admin")
def get_productos():
        return PC.get_all_productos_api()

@products_api.route("/delete/<int:id_venta>",methods=["DELETE"])
@login_required
@role_required("admin")
def delete_venta(id_venta):
    return PC.delete_producto(id_venta)