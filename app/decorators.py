from functools import wraps
from flask_login import current_user
from flask import abort,redirect,url_for

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):

            if not current_user.is_authenticated:
                abort(401)
                
            if current_user.role == 'admin':
                return f(*args, **kwargs)
            
            if current_user.role in roles:
                return f(*args, **kwargs)
            
            # if current_user.role not in roles:
            #     abort(403)
                
            if current_user.role == 'contador':
                return redirect(url_for("reportes.get_reportes"))
            elif current_user.role == 'vendedor':
                return redirect(url_for("ventas.all_products_students"))
            else:
                return redirect(url_for("dashboard.index"))
            
            # return f(*args, **kwargs)
        return wrapper
    return decorator