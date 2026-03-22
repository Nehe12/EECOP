'use strict'
$(document).ready(function () {
    $(".show-venta").on('click', function () {
        console.log("debug");

    })
    if ($("#ventas_table").length) {
        console.log("El elemento existe, la vista ya cargó");
        $.ajax({
            type: 'GET',
            url: 'http://127.0.0.1:5000/api/ventas/listar',
            contentType: 'application/json',
            success: function (response) {
                if (response.status = 'success') {
                    llenar_tabla(response)
                }
            }
        })
    }

    $(".show-venta").on('click', function () {
        console.log("List");
        let venta_id = $(this).data('id')
        console.log(venta_id);
        $.ajax({
            type: 'GET',
            url: `http://127.0.0.1:5000/api/ventas/detalle/`,
            contentType: 'application/json',
            data: { venta_id: venta_id },
            success: function (response) {
                if (response.status === "successful") {
                    console.log(" venta id ", response.detalle_venta);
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
                } else {
                    console.log("no se pudo obteenr el registro");

                }
            },
            error: function (xhr) {
                console.log(xhr);

            }
        })


    })

    function llenar_tabla(response) {
        const $tbody = $("#ventas-table-body");
        $tbody.empty();
        $.each(response.ventas, function (index, venta) {
            let $tr = $("<tr>");

            $tr.append($("<td>").text(venta.username)); // Vendedor
            $tr.append($("<td>").text(venta.nombre));   // Alumno
            $tr.append($("<td>").text(venta.tipo_pago));// Tipo de pago
            $tr.append($("<td>").text(venta.fecha));    // Fecha
            $tr.append($("<td>").text(venta.total));    // Total


            if ($('#role').val() === "admin") {
            const $acciones = $(`
                <td>
                    <a href="#" class="show-venta btn btn-info btn-sm" data-id="${venta.id}" data-bs-toggle="modal" data-bs-target="#verModal">
                        Ver
                    </a>
                    <a href="#" class="btn btn-danger btn-sm" data-id="${venta.id}">
                        Eliminar
                    </a>
                </td>
            `);
            $tr.append($acciones);
            }

            $tbody.append($tr);
        });

    }
})