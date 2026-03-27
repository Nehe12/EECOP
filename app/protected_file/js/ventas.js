'use strict'
$(document).ready(function () {
    let current_page_table = 1
    const token = document.querySelector('meta[name="csrf-token"]').getAttribute('content');

    $('#ventas-table-body').on('click', '.delete-venta', function () {
        let venta_id = $(this).data('id')
        Swal.fire({
            title: "Cambiar estado de la venta",
            text: "Ingresa el motivo de la cancelacion",
            icon: "warning",
            input: 'text',
            inputPlaceholder: 'Escribe aquí...',
            showCancelButton: true,
            confirmButtonColor: "#3085d6",
            cancelButtonColor: "#d33",
            confirmButtonText: "Si, hazlo!",
            inputValidator: (value) => {
                if (!value) {
                    return '¡Pon una descripcion!'
                }
            }
        }).then((result) => {
            let descripcion = result.value;
            if (result.isConfirmed)
                $.ajax({
                    url: `http://127.0.0.1:5000/api/ventas/delete/${venta_id}`,
                    type: 'DELETE',
                    contentType: 'application/json',
                    headers: {
                        'X-CSRFToken': token
                    },
                    data: JSON.stringify(descripcion),
                    success: function (response) {
                        if (response.status === "success") {
                            Swal.fire({
                                title: "Borrado!",
                                text: "La venta ha sido borrada.",
                                icon: "success"
                            });

                            get_ventas(current_page_table)
                        } else {
                            console.log("no se pudo eliminar la venta");

                        }
                    },
                    error: function (xhr) {
                        console.log(xhr);

                    }
                })
        });
    })
    if ($("#ventas_table").length) {
        console.log("El elemento existe, la vista ya cargó");
        get_ventas(1)
    }

    $('#ventas-table-body').on('click', '.show-venta', function () {
        console.log("List");
        let venta_id = $(this).data('id')
        console.log(venta_id);
        $.ajax({
            type: 'GET',
            url: `http://127.0.0.1:5000/api/ventas/detalle/${venta_id}`,
            contentType: 'application/json',
            headers: {
                'X-CSRFToken': token
            },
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


    function get_ventas(page = 1) {
        current_page_table = page
        $.ajax({
            type: 'GET',
            url: `http://127.0.0.1:5000/api/ventas/paginate?page=${page}&per_page=25`,
            contentType: 'application/json',
            success: function (response) {
                if (response.status === 'success') {
                    llenar_tabla_ventas(response.data);
                    render_pagination(response.data); // 👈 nuevo
                }
            }
        });
    }
    function llenar_tabla_ventas(data) {
        const $tbody = $("#ventas-table-body");
        $tbody.empty();
        $.each(data.ventas, function (index, venta) {
            let $tr = $("<tr>");

            $tr.append($("<td>").text(venta.username)); // Vendedor
            $tr.append($("<td>").text(venta.nombre));   // Alumno
            $tr.append($("<td>").text(venta.tipo_pago));// Tipo de pago
            $tr.append($("<td>").text(venta.fecha));    // Fecha
            $tr.append($("<td>").text(venta.total));    // Total


            if ($('#role').val() === "admin") {
                // $tr.append($("<td>").text(venta.estado));
                if (venta.tipo_pago == "credito") {
                    const b_pago = `<td>
                                        <button class=" btn  btn-sm ${venta.estado_credito == "pagado" ? "btn-success" : "btn-danger"}"  }>
                                            Pagar credito
                                        </button >
                                        <a class=" btn  btn-sm btn-info"  }>
                                            Restante $${venta.saldo}.00
                                        </a >
                                        <button class=" btn  btn-sm btn-secondary"  }>
                                            Pago $${venta.pagado}.00 de $${venta.total}.00
                                        </button >
                                    </td>
                                    `
                    $tr.append(b_pago)
                }else{
                 const b_pago=   `
                            <td>
                            <a class=" btn  btn-sm btn-info"  }>
                                            Venta a ${venta.tipo_pago}
                                        </a >
                            </td> 
                             `
                    $tr.append(b_pago)
                }
                // Total
                const $acciones = $(`
                    <td>
                        <a href="#" class="show-venta btn btn-info btn-sm" data-id="${venta.id}" data-bs-toggle="modal" data-bs-target="#verModal">
                            Detalles de la venta
                        </a>
                        <button class="delete-venta btn btn-danger btn-sm" data-id="${venta.id}" ${venta.estado !== "activa" ? "disabled" : ""}>
                            Eliminar
                        </button >
                    </td>
                `);
                $tr.append($acciones);

            }

            $tbody.append($tr);
        });

    }
    function render_pagination(pagination) {
        const container_pagination = $('#pagination');
        container_pagination.empty();
        console.log("pagina");
        if (pagination.current_page > 1) {
            let previus = $(`<button class="btn btn-sm btn-secondary me-1">Anterior</button>`);
            previus.click(() => get_ventas(pagination.current_page - 1))
            container_pagination.append(previus);
        }

        for (let i = 1; i <= pagination.pages; i++) {
            let btn = $(`<button class="btn btn-sm ${i === pagination.current_page ? 'btn-primary' : 'btn-secondary'} me-1">${i}</button>`);
            btn.click(() => get_ventas(i));
            container_pagination.append(btn)

        }
        if (pagination.current_page < pagination.pages) {
            let next = $(`<button class="btn btn-sm btn-secondary">Siguiente</button>`);
            next.click(() => get_ventas(pagination.current_page + 1));
            container_pagination.append(next);
        }
        let total = $(`<button class="btn btn-sm btn-secondary">${pagination.total}</button>`);
        container_pagination.append(total)



    }

    // Buscador en la vista para crear ventas 
    $("#buscador-productos-lista").on("keyup", function () {
        var value = $(this).val().toLowerCase();
        $("#productos-lista .card-productos").filter(function () {
            $(this).toggle($(this).text().toLowerCase().indexOf(value) > -1)
        });
    });

    $("#buscador-ventas-list").on("keyup", function () {
        var value = $(this).val().toLowerCase();
        $("#ventas-table-body tr").filter(function () {
            let producto = $(this).find(".card-title").text().toLowerCase();
            $(this).toggle(producto.indexOf(value) > -1)
        });
    });
})