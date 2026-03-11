from flask import Blueprint,render_template
from flask_login import login_required, current_user
from app.decorators import role_required

dashboard = Blueprint('dashboard', __name__, url_prefix="/dashboard")
@dashboard.route("/")
@login_required
def index():
    return render_template("dashboard/dashboard.html")