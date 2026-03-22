from flask import Blueprint,request
from flask_login import login_required
from app.decorators import role_required
import app.controllers.VentasController as VS

ventas_api = Blueprint("api_ventas", __name__, url_prefix="/api/ventas")

@ventas_api.route("/detalle",methods=["GET"])
@login_required
@role_required('admin')
def detalle_venta():
    venta_id = int(request.args.get('venta_id'))
    return VS.detalle_venta(venta_id)

@ventas_api.route("/listar",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def list_ventas():
    return VS.list_ventas()

@ventas_api.route("/paginate",methods=["GET"])
@login_required
@role_required("admin","vendedor","contador")
def list_ventas_pagiante():
    return VS.list_ventas_paginate()

