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

@ventas.route("/view",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def view_list_ventas():
    return VController.view_list_ventas()

@ventas.route("/view_paginate",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def view_list_ventas_paginate():
    return VController.view_list_ventas_paginate()