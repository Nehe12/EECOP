from app.models.alumno import Alumno
def get_alumnos():
    try:
        alumnos = Alumno.query.order_by(Alumno.id).all()
        return alumnos
    except Exception as e:
        error = "error"
        return e
    
def get_alumno(id):
    return Alumno.query.get(id)