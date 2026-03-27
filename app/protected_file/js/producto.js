'use strict'
$(document).ready(function () {
    const token = document.querySelector('meta[name="csrf-token"]').getAttribute('content');
    let current_page_product = 1
    console.log("Log");
    if ($('#contenido-productos-tbody').length) {
        console.log("Creado.....");
        get_productos(1)
    }
    $("#guardar-producto").on('click', function () {
        console.log("creando");
        let producto = $('#producto').val();
        let precio = $('#precio').val();
        let data = {
            producto: producto,
            precio: precio
        }
        $.ajax({
            type: 'POST',
            url: `http://127.0.0.1:5000/api/productos/crear`,
            contentType: 'application/json',
            headers: {
                'X-CSRFToken': token
            },
            data: JSON.stringify(data),
            success: function (response) {
                const new_producto = response.producto
                get_productos(current_page_product)
                $('#saveProducto')[0].reset();
                $('#nuevoProducto').modal('hide');

            }
        })

    })

    $('#contenido-productos-tbody').on('click', '.show-producto', function () {
        let id = $(this).data("id")
        const url = `http://127.0.0.1:5000/api/productos/${id}`
        $.ajax({
            type: 'GET',
            url: url,
            contentType: 'application/json',
            success: function (response) {
                if (response.status === "success") {
                    let producto = response.producto[0]
                    $('#id_product').val(producto.id)
                    $('#nombre_producto').val(producto.nombre)
                    $('#precio_producto').val(producto.precio)
                    if (producto.activo == true) {
                        $('#desactivar_producto').prop("checked", true)
                        $('#desac_producto').text('Desactivar')
                    } else {
                        $('#desactivar_producto').prop("checked", false)
                        $('#desac_producto').text('Activar')
                    }
                    console.log(producto);


                } else {
                    mostrarMensaje("error", "No puedes ver el producto");
                }
            },
            error: function (xhr) {
                console.log(xhr);

                mostrarMensaje("error", "Error del servidor al registrar la venta")
            }
        });
    });

    $('#contenido-productos-tbody').on('click', '.delete-producto', function () {
        let producto_id = $(this).data('id')
        console.log("Delete", producto_id);
        Swal.fire({
            title: "¿Desea desactivar este producto?",
            // text: "Ingresa el motivo de la cancelacion",
            icon: "warning",
            showCancelButton: true,
            confirmButtonColor: "#3085d6",
            cancelButtonColor: "#d33",
            confirmButtonText: "Si, hazlo!"
        }).then((result) => {
            if (result.isConfirmed)
                $.ajax({
                    url: `http://127.0.0.1:5000/api/productos/delete/${producto_id}`,
                    type: 'DELETE',
                    contentType: 'application/json',
                    headers: {
                        'X-CSRFToken': token
                    },
                    // data: JSON.stringify(descripcion),
                    success: function (response) {
                        if (response.status === "success") {
                            Swal.fire({
                                title: "Desactivado!",
                                text: "El producto ha sido desactivado.",
                                icon: "success"
                            });

                            get_productos(current_page_product)
                        } else {
                            console.log("no se pudo desactivar el producto");

                        }
                    },
                    error: function (xhr) {
                        console.log(xhr);

                    }
                })
        });

    })

    $('.update-product').on('click', function (e) {
        e.preventDefault()
        console.log("update");
        let id_producto = $('#id_product').val()
        let nombre = $('#nombre_producto').val()
        let precio = $('#precio_producto').val()
        let activo = $('#desactivar_producto').prop('checked') ? 1 : 0;
        let data_p = {
            id: id_producto,
            nombre: nombre,
            precio: precio,
            activo: activo
        }
        console.log(data_p);

        $.ajax({
            type: 'UPDATE',
            url: `http://127.0.0.1:5000/api/productos/update`,
            contentType: 'application/json',
            data: JSON.stringify(data_p),
            success: function (response) {
                let status = response.status;
                console.log(status);

                switch (status) {
                    case "success":
                        let p = response.producto;
                        console.log(p);

                        let row = $(`#producto-${p.id}`);
                        console.log("row", row);

                        row.find('.nombre_p').text(p.nombre);
                        row.find('.precio_p').text(p.precio);
                        row.find('.activo').text(p.activo ? 'Sí' : 'No');
                        mostrarMensaje("success", "Producto actualizado correctamente");
                        limpiarFormulario('#updateProducto')
                        $('#editarProducto').modal('hide');
                        break;
                    default:
                        mostrarMensaje("error", "No se pudo registrar la venta");
                        break;
                }
            }
        })
    })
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
    $("#buscador-producto").on("keyup", function () {
        var value = $(this).val().toLowerCase();
        $("#contenido-productos-tbody tr").filter(function () {
            $(this).toggle($(this).text().toLowerCase().indexOf(value) > -1)
        });
    });
    function get_productos(page) {
        current_page_product = page
        $.ajax({
            type: 'GET',
            url: `http://127.0.0.1:5000/api/productos/?page=${page}&per_page=15`,
            contentType: 'application/json',
            success: function (response) {
                if (response) {
                    llenar_tabla_productos(response.productos);
                    render_pagination_p(response); // 👈 nuevo
                }
            }
        });
    }
    function llenar_tabla_productos(productos) {
        const p_tbody = $('#contenido-productos-tbody');
        p_tbody.empty();
        $.each(productos, function (id, producto) {
            console.log(producto.activo);

            let tr = `
                <tr id="${producto.id}">
                    <td>${producto.id}</td>
                    <td>${producto.nombre}</td>
                    <td>${producto.precio}</td>
                    <td>${producto.activo == true ? "Si" : "No"}</td>
                    <td>
                            <a class="show-producto btn btn-warning btn-sm" data-id="${producto.id}"
                                data-bs-toggle="modal" data-bs-target="#editarProducto">
                                Ver
                            </a>

                            <button  class="delete-producto btn btn-danger btn-sm" data-id="${producto.id}" ${producto.activo == false  ? "hidden disabled" : ""}>
                                Desactivar
                            </button >
                    </td>
                </tr>
                 `
            p_tbody.append(tr);
        })

    }
    function render_pagination_p(response) {
        // console.log("PAGINATION", response);

        const container_pagination = $('#pagination_p');
        container_pagination.empty();
        if (response.current_page > 1) {
            let previus = $(`<button class="btn btn-sm btn-secondary me-1">Anterior</button>`);
            previus.click(() => get_productos(response.current_page - 1))
            container_pagination.append(previus);
        }
        for (let i = 1; i <= response.pages; i++) {
            let btn = $(`<button class="btn btn-sm ${i === response.current_page ? 'btn-primary' : 'btn-secondary'} me-1">${i}</button>`);
            btn.click(() => get_productos(i));
            container_pagination.append(btn)

        }
        if (response.current_page < response.pages) {
            let next = $(`<button class="btn btn-sm btn-secondary">Siguiente</button>`);
            next.click(() => get_productos(response.current_page + 1));
            container_pagination.append(next);
        }
        let total = $(`<button class="btn btn-sm btn-secondary">${response.total}</button>`);
        container_pagination.append(total)
    }

    //Efecto al seleccionar los productos
    $(".producto-card").click(function () {
        let card = $(this);
        card.addClass("clicked");
        setTimeout(function () {
            card.removeClass("clicked");
        }, 200);
        let producto = {
            id: card.data("id"),
            nombre: card.find(".card-title").text(),
            precio: parseFloat(card.find(".card-text").text().replace("$", ""))
        };

        console.log("Producto seleccionado:", producto);
    });
})