'use strict'
$(document).ready(function(){
    $(".show-venta").on('click',function(){
        console.log("List");
        let venta_id = $(this).data('id')
        console.log(venta_id);
        $.ajax({
            type:'GET',
            url:'http://127.0.0.1:5000/api/ventas/detalle',
            contentType: 'application/json',
            data:{venta_id:venta_id},
            success: function(response){
                if (response.status === "successful") {
                    console.log(" venta id ",response.detalle_venta);
                    let tabla_detallle = $('#tablaDetalle tbody').empty();
                    let campo_total = $('#totalVenta').text('')
                    let total_venta = 0;
                    response.detalle_venta.forEach(element => {
                        total_venta += element.precio;
                        let fila = `<tr>
                            <td>${element.cantidad}</td>
                            <td>${element.producto}</td>
                            <td>${element.precio}</td>
                        </tr>`;
                        tabla_detallle.append(fila);
                    });
                    campo_total.text(total_venta)
                    console.log("Total:", total_venta);
                }else{
                    console.log("no se pudo obteenr el registro");
                    
                }
            },
            error:function(xhr){
                console.log(xhr);
                
            }
        })
        
        
    })
})