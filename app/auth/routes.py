from flask import Blueprint, render_template, request, redirect, url_for,session
from flask_login import login_user, logout_user,login_required,current_user
from app.models.user import User


auth = Blueprint("auth", __name__, url_prefix="/auth")

@auth.route("/login", methods=["GET", "POST"])
def login():
    print("Entrando a login")
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    
    if request.method == "POST":
        user = User.query.filter_by(username=request.form["username"]).first()

        if user and user.check_password(request.form["password"]):
            session.permanent = True
            login_user(user)
            return redirect(url_for("dashboard.index"))
        
        return render_template("auth/login.html", error="Usuario o contraseña incorrectos")
        
    
    return render_template("auth/login.html")




@auth.route("/logout")
@login_required
def logout():
    logout_user()
    session.clear()
    return redirect(url_for("home"))