from flask import Blueprint,render_template
from flask_login import login_required
from app.decorators import role_required
import app.controllers.VentasController as VController

ventas = Blueprint("ventas",__name__,url_prefix="/ventas")

@ventas.route("/",methods=["GET"])
@login_required
@role_required("admin","vendedor")
def all_products_students():
    return VController.view_ventas()

@ventas.route("/crear", methods=["POST"])
@login_required
@role_required("admin", "vendedor")
def crear_venta():
    return VController.crear_venta()

@ventas.route("/listar",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def list_ventas():
    return VController.list_ventas()