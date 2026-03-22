'use strict'
$(document).ready(function () {
    // $('.input-group.date').datepicker({
    //     format: "dd/mm/yyyy",
    //     autoclose: true,
    //     todayHighlight: true
    // });
    $('#filtrar').on('click',function(){
        let inicio = $('#inicio').val()
        let fin = $('#fin').val()
        console.log(inicio, '----', fin);
        
    })
})