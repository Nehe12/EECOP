from flask_login import login_required,current_user
from app.decorators import role_required
import app.services.productoService as ProductS
import app.services.alumnoService as AlumnoS

#Get products and students
@login_required
def get_products_students():
    try:
        productos_row = ProductS.get_productos()
        alumno_row = AlumnoS.get_alumnos()
        return productos_row,alumno_row
    except Exception as e:
        return e