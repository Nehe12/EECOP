from flask import Blueprint,render_template
from flask_login import login_required
from app.decorators import role_required

reportes = Blueprint("reportes",__name__,url_prefix="/reportes")

@reportes.route("/",methods=["GET"])
@login_required
@role_required("admin","contador")
def get_reportes():
        return render_template("reportes/reportes.html")