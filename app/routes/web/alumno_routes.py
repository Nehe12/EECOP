from flask import Blueprint

alumnos = Blueprint("alumno",__name__,url_prefix="/alumnos")

@alumnos.route("/",methods=["GET"])
def get_alumnos():
    return "e"