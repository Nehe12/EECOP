$(document).ready(function () {
    const ctx = document.getElementById('myChart');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes'],
            datasets: [{
                label: 'Ventas',
                data: [65, 19, 60, 50, 10],
                borderWidth: 2
            }]
        }
    });
})
