from functools import wraps
from flask_login import current_user
from flask import abort,redirect,url_for

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):

            if not current_user.is_authenticated:
                abort(401)

            if current_user.role not in roles:
                # return redirect(url_for("dashboard.index"))
                abort(403)

            return f(*args, **kwargs)
        return wrapper
    return decorator