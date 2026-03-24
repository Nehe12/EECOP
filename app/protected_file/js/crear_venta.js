'use strict'
$(document).ready(function () {
    const token = document.querySelector('meta[name="csrf-token"]').getAttribute('content');
    configurarFechaHoy()
    var id_producto = [];
    let carrito = {};
    // Click en el card
    $(".producto-card").on("click", function () {

        let checkbox = $(this).find(".producto-checkbox");
        let id = checkbox.data("id");
        let nombre = checkbox.data("nombre");
        let precio = parseFloat(checkbox.data("precio"))

        if (carrito[id]) {
            carrito[id].cantidad += 1;
        } else {
            carrito[id] = { id: id, nombre: nombre, precio: precio, cantidad: 1 };
        }
        actualizarResumen();
    });
    $("#resumen-productos").on("click", ".btn-remove", function () {
        let id = $(this).data("id");
        if (carrito[id]) {
            carrito[id].cantidad -= 1;
            if (carrito[id].cantidad <= 0) {
                delete carrito[id];
            }
            actualizarResumen();
        }
    });

    //Enviar datos para ventas
    $('#form_crear_venta').on('submit', function (e) {
        console.log("enviando el formulario ");
        e.preventDefault(); // Evita recargar la página
        // const url = $(this).attr('action');
        const url = 'http://127.0.0.1:5000/ventas/crear'
        let fecha = $('#fecha').val();
        let alumno_id = $('#alumno').val();
        let tipo_pago = $('#tipo_pago').val();
        const data = {
            fecha: fecha,
            alumno: alumno_id,
            id_productos: carrito,
            tipo_pago: tipo_pago
        };
        console.log(data);
        $.ajax({
            type: 'POST',
            url: url,
            contentType: 'application/json',
            headers:{
                'X-CSRFToken': token
            },
            data: JSON.stringify(data),
            success: function (response) {
                let status = response.status;
                switch (status) {
                    case "success":
                        mostrarMensaje("success", "Venta registrada correctamente");
                        limpiarFormulario('#form_crear_venta')
                        // console.log(response);
                        break;
                    case "danger":
                        mostrarMensaje("danger", "Limite de credito");
                        break;
                    default:
                        mostrarMensaje("error", "No se pudo registrar la venta");
                        break;
                }
                // if (response.status === "success") {

                // } else {
                //     mostrarMensaje("error", "No se pudo registrar la venta");
                // }
            },
            error: function (xhr) {
                mostrarMensaje("error", "Error del servidor al registrar la venta")
            }
        });
    });
    
    //funciones
    //Actualizar los precios al seleccionar productos
    function actualizarResumen() {
        id_producto = []
        let total = 0;
        $("#resumen-productos").empty();

        // $(".producto-checkbox:checked").each(function () {
        for (let id in carrito) {
            let item = carrito[id];
            let subtotal = item.precio * item.cantidad;
            total += subtotal;

            let precio = parseFloat($(this).data("precio"));
            let nombre = $(this).data("nombre");
            // id_producto.push(id);
            // console.log('Id producto ${}', id_producto);
            console.log("Carrito", carrito);


            // total += precio;

            $("#resumen-productos").append(`
                <li class="list-group-item d-flex justify-content-between">
                    <span>${item.cantidad} - ${item.nombre} </span>
                    <span>
                    $${subtotal.toFixed(2)}
                    <button type="button" class="btn btn-sm btn-danger btn-remove" data-id="${id}">x</button>
                </span>
                </li>
            `);
            // });
        }
        console.log("total", total);

        $("#total").val(total.toFixed(2));
    }
    function configurarFechaHoy() {
        let hoy = new Date().toISOString().split('T')[0];
        $("#fecha").val(hoy);
        $("#fecha").attr("min", hoy);
        $("#fecha").attr("max", hoy);
    }

    function limpiarFormulario(id_form) {
        carrito = {};
        console.log(id_form);

        $(id_form)[0].reset();
        $(".producto-checkbox").prop("checked", false);
        $("#resumen-productos").empty();
        $("#total").val("0.00");
        configurarFechaHoy();
    }

    function mostrarMensaje(tipo, mensaje) {

        let clase = "";

        if (tipo === "success") {
            clase = "alert alert-success";
        } else if (tipo === "error") {
            clase = "alert alert-danger";
        } else {
            clase = "alert alert-warning";
        }

        $("#mensaje-venta").html(`
        <div class="${clase} alert-dismissible fade show" role="alert">
            ${mensaje}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `);

        // Desaparece automáticamente después de 4 segundos
        setTimeout(function () {
            $(".alert").alert('close');
        }, 2000);
    }


});