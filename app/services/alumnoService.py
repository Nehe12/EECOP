from flask_login import login_required
import app.repositories.alumno_repository as ar

@login_required
def get_alumnos():
    return ar.get_alumnos()
def get_alumno(id):
    return ar.get_alumno(id)