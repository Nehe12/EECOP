from flask import Blueprint,render_template
from flask_login import login_required
from app.decorators import role_required
import app.controllers.VentasController as VController
import app.controllers.ProductoController as PController


'''Blueprint section'''

dashboard = Blueprint("dashboard",__name__,url_prefix="/dashboard")
productos = Blueprint("productos",__name__,url_prefix="/productos")

'''Routes section'''
'''Routes dashboard'''
@dashboard.route("/",methods=["GET"])
@login_required
def index():
    return render_template("dashboard/dashboard.html")

@productos.route("/",methods=["GET"])
# @login_required
def all_productos():
    try:
        productos = PController.get_all_products()
        type(productos)
        print (f"Productos {productos}")
        return render_template("productos/productos.html",productos=productos)
    except Exception as e:
        return e