// SPPL Project Management Dashboard - Interactive JavaScript
// Handles charts, API calls, and dashboard interactions

// Global variables for charts
let statusChart, teamChart, budgetChart;

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 SPPL Dashboard Initializing...');
    initializeDashboard();
    loadDashboardData();
    
    // Set up auto-refresh every 5 minutes
    setInterval(refreshData, 300000);
});

/**
 * Initialize dashboard components
 */
function initializeDashboard() {
    updateTimestamp();
    setupEventListeners();
    initializeCharts();
}

/**
 * Load all dashboard data from API endpoints
 */
async function loadDashboardData() {
    try {
        console.log('📊 Loading dashboard data...');
        
        // Load KPIs
        const kpis = await fetchAPI('/api/kpis');
        updateKPIs(kpis);
        
        // Load chart data
        const [statusData, teamData, budgetData] = await Promise.all([
            fetchAPI('/api/charts/status'),
            fetchAPI('/api/charts/team'),
            fetchAPI('/api/charts/budget')
        ]);
        
        updateCharts(statusData, teamData, budgetData);
        
        console.log('✅ Dashboard data loaded successfully');
        
    } catch (error) {
        console.error('❌ Error loading dashboard data:', error);
        showAlert('Error loading dashboard data. Please refresh the page.', 'danger');
    }
}

/**
 * Fetch data from API endpoint
 */
async function fetchAPI(endpoint) {
    const response = await fetch(endpoint);
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
}

/**
 * Update KPI cards with latest data
 */
function updateKPIs(data) {
    document.getElementById('totalProjects').textContent = data.total_projects || '14';
    document.getElementById('activeProjects').textContent = data.active_projects || '3';
    document.getElementById('delayedProjects').textContent = data.delayed_projects || '3';
    document.getElementById('budgetUtilization').textContent = (data.budget_utilization || 98.1) + '%';
}

/**
 * Initialize all charts
 */
function initializeCharts() {
    // Status Chart (Pie)
    const statusCtx = document.getElementById('statusChart').getContext('2d');
    statusChart = new Chart(statusCtx, {
        type: 'doughnut',
        data: {
            labels: ['Delayed', 'Pipeline'],
            datasets: [{
                data: [3, 11],
                backgroundColor: ['#dc3545', '#ffc107'],
                borderWidth: 2,
                borderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        usePointStyle: true,
                        padding: 20
                    }
                }
            }
        }
    });
    
    // Team Chart (Bar)
    const teamCtx = document.getElementById('teamChart').getContext('2d');
    teamChart = new Chart(teamCtx, {
        type: 'bar',
        data: {
            labels: ['Ramana', 'Aditya', 'Ramana/Aditya'],
            datasets: [{
                label: 'Projects',
                data: [11, 2, 1],
                backgroundColor: ['#0d6efd', '#198754', '#ffc107'],
                borderRadius: 8,
                borderSkipped: false
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: { stepSize: 1 }
                }
            }
        }
    });
    
    // Budget Chart (Bar)
    const budgetCtx = document.getElementById('budgetChart').getContext('2d');
    budgetChart = new Chart(budgetCtx, {
        type: 'bar',
        data: {
            labels: ['Travel & Conv...', 'Legal Opinion', 'NOC Approvals', 'PESO Approval', 'Other Expenses'],
            datasets: [{
                label: 'Budgeted (₹)',
                data: [120000, 5000, 1300000, 25000, 18500],
                backgroundColor: 'rgba(13, 110, 253, 0.8)',
                borderRadius: 4
            }, {
                label: 'Actual (₹)',
                data: [25659, 0, 1300000, 0, 2745],
                backgroundColor: 'rgba(25, 135, 84, 0.8)',
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: 'top' } },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '₹' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
}

/**
 * Update charts with new data
 */
function updateCharts(statusData, teamData, budgetData) {
    if (statusChart && statusData) {
        statusChart.data.labels = statusData.labels;
        statusChart.data.datasets[0].data = statusData.data;
        statusChart.update();
    }
    
    if (teamChart && teamData) {
        teamChart.data.labels = teamData.labels;
        teamChart.data.datasets[0].data = teamData.data;
        teamChart.update();
    }
    
    if (budgetChart && budgetData) {
        budgetChart.data.labels = budgetData.labels;
        budgetChart.data.datasets[0].data = budgetData.budgeted;
        budgetChart.data.datasets[1].data = budgetData.actual;
        budgetChart.update();
    }
}

/**
 * Refresh all dashboard data
 */
async function refreshData() {
    console.log('🔄 Refreshing dashboard data...');
    
    try {
        const refreshBtn = document.querySelector('[onclick="refreshData()"]');
        const originalContent = refreshBtn.innerHTML;
        refreshBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Refreshing...';
        refreshBtn.disabled = true;
        
        await loadDashboardData();
        updateTimestamp();
        
        showAlert('Dashboard data refreshed successfully!', 'success', 3000);
        
        refreshBtn.innerHTML = originalContent;
        refreshBtn.disabled = false;
        
    } catch (error) {
        console.error('❌ Error refreshing data:', error);
        showAlert('Failed to refresh data. Please try again.', 'danger');
    }
}

/**
 * Generate weekly report
 */
async function generateWeeklyReport() {
    try {
        const report = await fetchAPI('/api/reports/weekly');
        displayReport('Weekly Report', report);
    } catch (error) {
        showAlert('Failed to generate weekly report.', 'danger');
    }
}

/**
 * Generate monthly report
 */
async function generateMonthlyReport() {
    try {
        const report = await fetchAPI('/api/reports/monthly');
        displayReport('Monthly Report', report);
    } catch (error) {
        showAlert('Failed to generate monthly report.', 'danger');
    }
}

/**
 * Send email alerts
 */
async function sendEmailAlerts() {
    try {
        const btn = event.target;
        const originalContent = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
        btn.disabled = true;
        
        const result = await fetchAPI('/api/send-email-alerts');
        showAlert(`Email alerts processed: ${result.alerts_sent} alerts sent`, 'success');
        
        btn.innerHTML = originalContent;
        btn.disabled = false;
        
    } catch (error) {
        showAlert('Failed to send email alerts.', 'danger');
    }
}

/**
 * View project details
 */
async function viewProjectDetails() {
    try {
        const projects = await fetchAPI('/api/projects');
        displayProjectDetails(projects);
    } catch (error) {
        showAlert('Failed to load project details.', 'danger');
    }
}

/**
 * Display report in modal
 */
function displayReport(title, reportData) {
    const modal = new bootstrap.Modal(document.getElementById('reportModal'));
    const modalTitle = document.getElementById('reportModalTitle');
    const modalBody = document.getElementById('reportModalBody');
    
    modalTitle.textContent = title;
    
    let content = `
        <div class="report-content">
            <h4>${reportData.title}</h4>
            <p class="text-muted mb-4">${reportData.period || ''}</p>
    `;
    
    // Handle different report types
    if (reportData.executive_summary) {
        // Monthly Report
        content += `
            <div class="row mb-4">
                <div class="col-md-6">
                    <h6 class="text-primary">Executive Summary</h6>
                    <ul class="list-unstyled">
        `;
        Object.entries(reportData.executive_summary).forEach(([key, value]) => {
            content += `<li><strong>${key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}:</strong> ${value}</li>`;
        });
        
        content += `
                    </ul>
                </div>
                <div class="col-md-6">
                    <h6 class="text-primary">Key Metrics</h6>
                    <ul class="list-unstyled">
        `;
        
        if (reportData.key_metrics) {
            Object.entries(reportData.key_metrics).forEach(([key, value]) => {
                content += `<li><strong>${key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}:</strong> ${value}</li>`;
            });
        }
        
        content += `</ul></div></div>`;
        
        // Add delayed projects if available
        if (reportData.delayed_projects && reportData.delayed_projects.length > 0) {
            content += `
                <div class="row mb-4">
                    <div class="col-12">
                        <h6 class="text-danger">Critical Delayed Projects</h6>
                        <div class="table-responsive">
                            <table class="table table-sm table-striped">
                                <thead>
                                    <tr>
                                        <th>Project</th>
                                        <th>City</th>
                                        <th>Officer</th>
                                        <th>Delay (Days)</th>
                                    </tr>
                                </thead>
                                <tbody>
            `;
            
            reportData.delayed_projects.forEach(project => {
                content += `
                    <tr>
                        <td>${project.name}</td>
                        <td>${project.city}</td>
                        <td>${project.officer}</td>
                        <td><span class="badge bg-danger">${project.delay_days}</span></td>
                    </tr>
                `;
            });
            
            content += `</tbody></table></div></div></div>`;
        }
        
        // Add budget summary if available
        if (reportData.budget_summary) {
            content += `
                <div class="row">
                    <div class="col-12">
                        <h6 class="text-success">Budget Summary</h6>
                        <div class="row">
                            <div class="col-md-3">
                                <small class="text-muted">Total Budget</small>
                                <div class="h6">₹${reportData.budget_summary.total_budget.toLocaleString()}</div>
                            </div>
                            <div class="col-md-3">
                                <small class="text-muted">Total Spent</small>
                                <div class="h6">₹${reportData.budget_summary.total_spent.toLocaleString()}</div>
                            </div>
                            <div class="col-md-3">
                                <small class="text-muted">Utilization Rate</small>
                                <div class="h6">${reportData.budget_summary.utilization_rate}%</div>
                            </div>
                            <div class="col-md-3">
                                <small class="text-muted">Major Expenses</small>
                                <div class="h6">${reportData.budget_summary.major_expenses?.length || 0}</div>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        }
        
    } else if (reportData.summary) {
        // Weekly Report
        content += `
            <div class="row">
                <div class="col-md-6">
                    <h6 class="text-primary">Summary</h6>
                    <ul class="list-unstyled">
        `;
        Object.entries(reportData.summary).forEach(([key, value]) => {
            content += `<li><strong>${key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}:</strong> ${value}</li>`;
        });
        content += `</ul></div></div>`;
        
        // Add delayed projects for weekly report
        if (reportData.delayed_projects && reportData.delayed_projects.length > 0) {
            content += `
                <div class="row mt-3">
                    <div class="col-12">
                        <h6 class="text-warning">Delayed Projects</h6>
                        <ul class="list-unstyled">
            `;
            
            reportData.delayed_projects.forEach(project => {
                content += `<li>• <strong>${project.name}</strong> (${project.delay_days} days) - ${project.officer}</li>`;
            });
            
            content += `</ul></div></div>`;
        }
    }
    
    content += `</div>`;
    modalBody.innerHTML = content;
    modal.show();
}

/**
 * Display project details in modal
 */
function displayProjectDetails(projects) {
    const modal = new bootstrap.Modal(document.getElementById('reportModal'));
    const modalTitle = document.getElementById('reportModalTitle');
    const modalBody = document.getElementById('reportModalBody');
    
    modalTitle.textContent = 'Project Details';
    
    let content = `
        <div class="table-responsive">
            <table class="table table-striped">
                <thead>
                    <tr>
                        <th>Project Name</th>
                        <th>City</th>
                        <th>Status</th>
                        <th>BD Officer</th>
                        <th>Delay (Days)</th>
                    </tr>
                </thead>
                <tbody>
    `;
    
    projects.forEach(project => {
        const statusClass = project.status === 'Delayed' ? 'text-danger' : 
                           project.status === 'Pipeline' ? 'text-warning' : 'text-success';
        
        content += `
            <tr>
                <td>${project.name}</td>
                <td>${project.city}</td>
                <td><span class="${statusClass}">${project.status}</span></td>
                <td>${project.bd_officer || 'N/A'}</td>
                <td>${project.delay_days || 0}</td>
            </tr>
        `;
    });
    
    content += `</tbody></table></div>`;
    modalBody.innerHTML = content;
    modal.show();
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info', duration = 5000) {
    const alertsContainer = document.getElementById('alertsContainer');
    
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : 
                         type === 'danger' ? 'exclamation-triangle' : 
                         type === 'warning' ? 'exclamation-circle' : 'info-circle'} me-2"></i>
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertsContainer.appendChild(alert);
    
    if (duration > 0) {
        setTimeout(() => {
            if (alert.parentNode) {
                alert.remove();
            }
        }, duration);
    }
}

/**
 * Update timestamp
 */
function updateTimestamp() {
    const now = new Date();
    const timestamp = now.toLocaleString('en-IN', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
    
    document.getElementById('timestamp').textContent = timestamp;
}

/**
 * Print report
 */
function printReport() {
    window.print();
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    console.log('📡 Event listeners setup complete');
}

console.log('✅ SPPL Dashboard JavaScript loaded successfully');
