document.addEventListener('DOMContentLoaded', function() {

    //////// Income Chart ///////////

    const incomeCanvas = document.getElementById('incomeChart');
    if (incomeCanvas) {
        new Chart(incomeCanvas, {
            type: 'doughnut',
            data: {
                labels: JSON.parse(incomeCanvas.dataset.labels || '[]'),
                datasets: [{
                    data: JSON.parse(incomeCanvas.dataset.values || '[]'),
                    backgroundColor: [
                        '#27ae60', '#17a2b8', '#ffc107',
                        '#20c997', '#6f42c1', '#fd7e14'
                    ],
                    borderWidth: 2,
                    borderColor: '#fff'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            font: { size: 14 }
                        }
                    }
                }
            }
        });
    }

    //////////// Expense Chart ///////////

    const expenseCanvas = document.getElementById('expenseChart');
    if (expenseCanvas) {
        new Chart(expenseCanvas, {
            type: 'doughnut',
            data: {
                labels: JSON.parse(expenseCanvas.dataset.labels || '[]'),
                datasets: [{
                    data: JSON.parse(expenseCanvas.dataset.values || '[]'),
                    backgroundColor: [
                        '#e74c3c', '#c0392b', '#fd7e14',
                        '#f39c12', '#8e44ad', '#95a5a6'
                    ],
                    borderWidth: 2,
                    borderColor: '#fff'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            font: { size: 14 },
                            boxWidth: 20,
                            boxHeight: 20,
                        }
                    }
                }
            }
        });
    }
});