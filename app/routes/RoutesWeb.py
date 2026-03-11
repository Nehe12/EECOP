from flask import Blueprint,render_template
from flask_login import login_required
import app.controllers.VentasController as VController
import app.controllers.ProductoController as PController

'''Blueprint section'''

ventas = Blueprint("ventas",__name__,url_prefix="/ventas")
dashboard = Blueprint("dashboard",__name__,url_prefix="/dashboard")
productos = Blueprint("productos",__name__,url_prefix="/productos")

@ventas.route("/web",methods=["GET"])
def all_ventas():
    return "Hola es una ruta web"

@dashboard.route("/web",methods=["GET"])
def show_dashboard():
    return "This is a dashboard"

@productos.route("/",methods=["GET"])
@login_required
def all_productos():
    productos = PController.get_all_products()
    type(productos)
    print (f"Productos {productos}")
    return render_template("productos/productos.html",productos=productos)