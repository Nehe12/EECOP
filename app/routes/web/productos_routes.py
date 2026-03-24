from flask import Blueprint,render_template,jsonify
from flask_login import login_required
from app.controllers.ProductoController import ProductoController as PController
from app.decorators import role_required


productos = Blueprint("productos",__name__,url_prefix="/productos")

@productos.route("/",methods=["GET"])
@login_required
@role_required("admin")
def view_productos():
        return PController.view_productos()
    
@productos.route("/<int:id>",methods=["GET"])
@login_required
@role_required("admin")
def show_producto(id):
    # return str(id)
    try:
        return PController.get_product(id)
    except Exception as e:
        raise e
    
# @productos.route("/crear",methods=["POST"])
# @login_required
# @role_required("admin")
# def crear_producto():
#     return PController.crear_producto()