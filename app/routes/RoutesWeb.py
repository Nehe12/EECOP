from flask import Blueprint,render_template
from flask_login import login_required
from app.decorators import role_required

'''Blueprint section'''

dashboard = Blueprint("dashboard",__name__,url_prefix="/dashboard")

'''Routes dashboard'''
@dashboard.route("/",methods=["GET"])
@login_required
@role_required("admin")
def index():
    return render_template("dashboard/dashboard.html")

