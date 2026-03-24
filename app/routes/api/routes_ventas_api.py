from flask import Blueprint,request
from flask_login import login_required
from app.decorators import role_required
import app.controllers.VentasController as VS

ventas_api = Blueprint("api_ventas", __name__, url_prefix="/api/ventas")

@ventas_api.route("/detalle/<int:id_venta>",methods=["GET"])
@login_required
@role_required('admin')
def detalle_venta(id_venta):
    # id_venta = int(request.args.get('venta_id'))
    return VS.detalle_venta(id_venta)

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

@ventas_api.route("/delete/<int:id_venta>",methods=["DELETE"])
@login_required
@role_required("admin")
def delete_venta(id_venta):
    return VS.delete_venta(id_venta)

