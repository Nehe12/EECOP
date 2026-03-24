from app.repositories.producto_repository import ProductoRepository as PRepository
from flask_login import login_required
from app.extensions import db
from flask import jsonify

class ProductoService:
    @login_required
    def get_productos():
        try:
            return PRepository.get_products()
        except Exception as e:
            raise e
        
    def get_productos_paginate(page,per_page):
        try:
            
            pagination_product = PRepository.get_products_paginate(page,per_page)
            print(type(pagination_product))
            # print(f"hjhsdf {pagination_product.items}")   
            productos = [p.to_dict() for p in pagination_product.items]
            # print(f"Debug{productos}")
            return jsonify({
                "productos":productos,
                "total":pagination_product.total,
                'pages':pagination_product.pages,
                'current_page':pagination_product.page
                
            })
        except Exception as e:
            raise e

    def get_producto(id):
        try:
            product_row = PRepository.get_producto(id)
            # product_dic = [p.to_dict() for p in product_row]
            return product_row
        except Exception as e:
            raise e

    def update_producto(id,nombre,precio,activo):
        try:
            data = {
                'id':id,
                'nombre':nombre,
                'precio':precio,
                'activo':activo
            }
            producto=PRepository.update_producto(data)
            db.session.commit()
            return producto
        except Exception as e:
            raise e
        
    def guardar_producto(producto,precio):
        try:
            data = {
                'nombre':producto,
                'precio':precio,
            }
            nuevo_producto = PRepository.guardar_producto(data)
            db.session.commit()
            db.session.refresh(nuevo_producto)
            return jsonify({
                'producto':nuevo_producto.to_dict()
            })
        except Exception as e:
            return f"error: {str(e)}", 500 
        except KeyError as ke:
            return jsonify({
                'status':'error',
                "message": f"Falta un dato obligatorio: {str(ke)}"
            }),400
    
    def delete_producto(id):
        producto = PRepository.delete_producto(id)
        producto = producto.id    
        db.session.commit()
        return jsonify({
            "status":"success",
            "venta":producto
        })