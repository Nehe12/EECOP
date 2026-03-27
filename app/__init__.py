from flask import Flask,redirect, url_for,render_template, session,request,flash,send_from_directory
from config import Config
from app.extensions import db, login_manager
from flask_login import current_user,logout_user,login_required
from werkzeug.security import generate_password_hash
from datetime import timedelta
from time import time
from .errors.handlers import register_error_handlers
from flask_wtf import CSRFProtect
import os
from .decorators import role_required

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    csrf = CSRFProtect(app)

    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=30)  # sesión expira en 30 minutos
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SECURE"] = True 

    db.init_app(app)
    login_manager.init_app(app)

    from app.models.alumno import Alumno
    from app.models.detalle_venta import DetalleVenta
    from .models.credito import Credito
    from .models.HistorialCredito import HistorialCredito
    from app.models.movimiento_dinero import MovimientoDinero
    from app.models.padre import Padre
    from app.models.pago import Pago
    from app.models.PagoDetalle import PagoDetalle
    from app.models.producto import Producto
    from app.models.user import User
    from app.models.venta import Venta

    with app.app_context():
        db.create_all()
        usuario = "admin"
        if not User.query.filter_by(username=usuario).first():
            admin_user = User(
                username = usuario,
                password_hash = generate_password_hash("admin123"),
                role = "admin"
            )
            db.session.add(admin_user)
            db.session.commit()
            print("Usuario Creado")
    #Rutes web
    from app.auth.routes import auth
    from app.routes.RoutesWeb import dashboard
    from app.routes.web.ventas_routes import ventas
    from app.routes.web.productos_routes import productos
    from app.routes.web.alumno_routes import alumnos
    from app.routes.web.reportes_routes import reportes
    #Rutes api
    from app.routes.api.routes_ventas_api import ventas_api
    from app.routes.api.routes_productos_api import products_api

    #Web
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(ventas)
    app.register_blueprint(productos)
    app.register_blueprint(alumnos)
    app.register_blueprint(reportes)
    #Api
    app.register_blueprint(ventas_api)
    app.register_blueprint(products_api)

    @app.before_request
    def save_last_route():
        if current_user.is_authenticated:
            if request.endpoint not in ('static',):
                session['last_route'] = request.path
    def check_session_timeout():
        if current_user.is_authenticated:
            now = time()
            timeout = 30 * 60

            last_activity = session.get("last_activity")
            if last_activity:
                elapsed = now - last_activity
                if elapsed > timeout:
                    logout_user()  # cierra sesión
                    session.clear()  # limpia la sesión
                    flash("Tu sesión ha expirado por inactividad.", "warning")
                    return redirect(url_for("auth.login"))

            # actualiza último tiempo de actividad
            session["last_activity"] = now

    @app.route("/protected_file/<path:filename>")
    @login_required
    def protected_file(filename):
        base_dir = os.path.join(app.root_path,"protected_file")
        return send_from_directory(base_dir,filename)

    @app.route("/")
    def home():
        if current_user.is_authenticated:
            last_route = url_for("dashboard.index")
            return redirect(last_route)
        return render_template("index.html")
    
    register_error_handlers(app)
    print(app.url_map)
    return app