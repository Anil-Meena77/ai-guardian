function renderScoreChart(canvasId, dataArray) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    
    // Gradient fill for line chart
    let gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(139, 92, 246, 0.5)'); // brandPurple
    gradient.addColorStop(1, 'rgba(139, 92, 246, 0.0)');
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            datasets: [{
                label: 'AI Behavior Score',
                data: dataArray,
                borderColor: '#8b5cf6',
                backgroundColor: gradient,
                tension: 0.4,
                fill: true,
                pointBackgroundColor: '#3b82f6',
                pointBorderColor: '#fff',
                pointHoverBackgroundColor: '#fff',
                pointHoverBorderColor: '#3b82f6',
                borderWidth: 3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#e2e8f0', font: { family: "'Inter', sans-serif" } }
                }
            },
            scales: {
                y: { 
                    min: 0, max: 100, 
                    ticks: { color: '#94a3b8' }, 
                    grid: { color: 'rgba(51, 65, 85, 0.5)' } 
                },
                x: { 
                    ticks: { color: '#94a3b8' }, 
                    grid: { color: 'rgba(51, 65, 85, 0.5)' } 
                }
            }
        }
    });
}
