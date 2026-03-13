import app.repositories.producto_repository as PRepository
from flask_login import login_required

@login_required
def get_productos():
    return PRepository.get_products()

def get_producto(id):
    return PRepository.get_producto(id)