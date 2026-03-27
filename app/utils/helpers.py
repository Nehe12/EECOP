from app.models.producto  import Producto
from app.services.productoService import ProductoService as PService
from app.repositories.historial_credito_repository import calcular_saldo

def total_precios(precios):
    if isinstance(precios,(list,tuple)):
        if all(isinstance(p,(int,float)) for p in precios):
            return sum(precios)
        else:
            raise ValueError("Todos los valores deben ser numeros")
    elif isinstance(precios,(int,float)):
        return precios
    
def calcular_total(productos_dict):
    ids = [int(k) for k in productos_dict.keys()]
    productos = PService.get_producto(ids)
    # print(f"precios {productos}")
    precios = [p.precio * productos_dict[str(p.id)]["cantidad"] for p in productos]
    print(f"Calculos {precios}")
    precio_total = total_precios(precios)
    return precio_total

def calcular_saldo_alumno(alumno_id):
    try:
        return calcular_saldo(alumno_id)
    except Exception as e:
        raise e

