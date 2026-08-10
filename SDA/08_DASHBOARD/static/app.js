/* =====================================================================
   SDA Dashboard — Client-side JavaScript
   ===================================================================== */

// =====================================================================
// Utilities
// =====================================================================
const Dashboard = {
    refreshInterval: 30000,
    refreshTimer: null,
    currentPage: 'dashboard',

    // Format timestamp
    formatTime(isoString) {
        const date = new Date(isoString);
        return date.toLocaleString('vi-VN', {
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    },

    // Format relative time
    timeAgo(isoString) {
        const seconds = Math.floor((new Date() - new Date(isoString)) / 1000);
        if (seconds < 60) return `${seconds} giây trước`;
        const minutes = Math.floor(seconds / 60);
        if (minutes < 60) return `${minutes} phút trước`;
        const hours = Math.floor(minutes / 60);
        if (hours < 24) return `${hours} giờ trước`;
        const days = Math.floor(hours / 24);
        return `${days} ngày trước`;
    },

    // Escape HTML
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    },

    // Show/hide loading
    showLoading(container) {
        if (container) {
            container.innerHTML = `
                <div class="loading">
                    <div class="loading-spinner"></div>
                    <span>Đang tải dữ liệu...</span>
                </div>
            `;
        }
    },

    // Show error
    showError(container, message) {
        if (container) {
            container.innerHTML = `
                <div class="empty-state">
                    <div class="empty-icon">⚠️</div>
                    <p>${this.escapeHtml(message || 'Không thể tải dữ liệu')}</p>
                </div>
            `;
        }
    },

    // Show empty state
    showEmpty(container, message) {
        if (container) {
            container.innerHTML = `
                <div class="empty-state">
                    <div class="empty-icon">📭</div>
                    <p>${this.escapeHtml(message || 'Không có dữ liệu')}</p>
                </div>
            `;
        }
    },

    // Status badge HTML
    statusBadge(status) {
        const labels = {
            running: 'Đang chạy',
            stopped: 'Dừng',
            degraded: 'Suy giảm',
            maintenance: 'Bảo trì',
            unknown: 'Không rõ'
        };
        return `<span class="status-badge ${status}">${labels[status] || status}</span>`;
    },

    // Severity badge HTML
    severityBadge(severity) {
        const labels = {
            critical: 'Nghiêm trọng',
            high: 'Cao',
            medium: 'Trung bình',
            low: 'Thấp',
            info: 'Thông tin'
        };
        return `<span class="severity-badge ${severity}">${labels[severity] || severity}</span>`;
    },

    // Activity type icon
    activityIcon(type) {
        const icons = {
            login: '🔐',
            logout: '🚪',
            system_update: '🔄',
            alert_created: '⚠️',
            alert_resolved: '✅',
            config_change: '⚙️',
            data_sync: '📊',
            backup: '💾'
        };
        return icons[type] || '📋';
    },

    // Activity type label
    activityLabel(type) {
        const labels = {
            login: 'Đăng nhập',
            logout: 'Đăng xuất',
            system_update: 'Cập nhật hệ thống',
            alert_created: 'Tạo cảnh báo',
            alert_resolved: 'Giải quyết cảnh báo',
            config_change: 'Thay đổi cấu hình',
            data_sync: 'Đồng bộ dữ liệu',
            backup: 'Sao lưu'
        };
        return labels[type] || type;
    },

    // API helper
    async api(url, options = {}) {
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };
        const response = await fetch(url, { ...options, headers });
        if (!response.ok) {
            const error = await response.json().catch(() => ({}));
            throw new Error(error.message || 'Lỗi API');
        }
        return response.json();
    },

    // Update last updated time
    updateLastUpdated() {
        const el = document.getElementById('last-updated');
        if (el) {
            el.textContent = `Cập nhật: ${new Date().toLocaleTimeString('vi-VN')}`;
        }
    },

    // Start auto refresh
    startAutoRefresh(callback) {
        this.stopAutoRefresh();
        this.refreshTimer = setInterval(() => {
            if (typeof callback === 'function') {
                callback();
            }
        }, this.refreshInterval);
    },

    // Stop auto refresh
    stopAutoRefresh() {
        if (this.refreshTimer) {
            clearInterval(this.refreshTimer);
            this.refreshTimer = null;
        }
    }
};

// =====================================================================
// Login Page
// =====================================================================
async function handleLogin(event) {
    event.preventDefault();

    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;
    const errorEl = document.getElementById('login-error');

    if (!username || !password) {
        errorEl.textContent = 'Vui lòng nhập tên đăng nhập và mật khẩu';
        errorEl.classList.add('show');
        return;
    }

    try {
        const result = await Dashboard.api('/api/v1/auth/login', {
            method: 'POST',
            body: JSON.stringify({ username, password })
        });

        if (result.success) {
            window.location.href = '/dashboard';
        } else {
            errorEl.textContent = result.message || 'Đăng nhập thất bại';
            errorEl.classList.add('show');
        }
    } catch (error) {
        errorEl.textContent = error.message || 'Lỗi đăng nhập';
        errorEl.classList.add('show');
    }
}

// =====================================================================
// Dashboard Page
// =====================================================================
async function loadOverview() {
    const container = document.getElementById('kpi-grid');
    if (!container) return;

    Dashboard.showLoading(container);

    try {
        const result = await Dashboard.api('/api/v1/overview');
        const data = result.data;

        container.innerHTML = `
            <div class="kpi-card info">
                <div class="kpi-icon">🖥️</div>
                <div class="kpi-value">${data.total_systems}</div>
                <div class="kpi-label">Tổng hệ thống</div>
            </div>
            <div class="kpi-card success">
                <div class="kpi-icon">✅</div>
                <div class="kpi-value">${data.running_count}</div>
                <div class="kpi-label">Đang chạy</div>
            </div>
            <div class="kpi-card warning">
                <div class="kpi-icon">⚠️</div>
                <div class="kpi-value">${data.degraded_count}</div>
                <div class="kpi-label">Suy giảm</div>
            </div>
            <div class="kpi-card danger">
                <div class="kpi-icon">⛔</div>
                <div class="kpi-value">${data.stopped_count}</div>
                <div class="kpi-label">Dừng</div>
            </div>
            <div class="kpi-card purple">
                <div class="kpi-icon">🔧</div>
                <div class="kpi-value">${data.maintenance_count}</div>
                <div class="kpi-label">Bảo trì</div>
            </div>
            <div class="kpi-card teal">
                <div class="kpi-icon">📈</div>
                <div class="kpi-value">${data.uptime_avg}%</div>
                <div class="kpi-label">Uptime TB</div>
            </div>
        `;

        // Charts
        renderStatusChart(data.status_distribution);
        renderCpuChart(data.cpu_by_group);
        renderMemoryChart(data.memory_by_group);

        Dashboard.updateLastUpdated();
    } catch (error) {
        Dashboard.showError(container, error.message);
    }
}

// =====================================================================
// Charts
// =====================================================================
function renderStatusChart(data) {
    const canvas = document.getElementById('status-chart');
    if (!canvas || !data) return;

    const ctx = canvas.getContext('2d');
    const total = data.reduce((sum, item) => sum + item.value, 0) || 1;

    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw donut chart
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const radius = Math.min(centerX, centerY) - 20;
    const innerRadius = radius * 0.6;

    let startAngle = -Math.PI / 2;

    data.forEach(item => {
        const sliceAngle = (item.value / total) * 2 * Math.PI;
        const endAngle = startAngle + sliceAngle;

        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, startAngle, endAngle);
        ctx.arc(centerX, centerY, innerRadius, endAngle, startAngle, true);
        ctx.closePath();
        ctx.fillStyle = item.color;
        ctx.fill();

        startAngle = endAngle;
    });

    // Center text
    ctx.fillStyle = '#cdd6f4';
    ctx.font = 'bold 24px sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(total, centerX, centerY - 10);
    ctx.font = '12px sans-serif';
    ctx.fillStyle = '#a6adc8';
    ctx.fillText('Hệ thống', centerX, centerY + 20);

    // Legend
    const legendEl = document.getElementById('status-legend');
    if (legendEl) {
        legendEl.innerHTML = data.map(item => `
            <div style="display:flex;align-items:center;margin:4px 0;font-size:13px;">
                <span style="width:12px;height:12px;border-radius:50%;background:${item.color};margin-right:8px;"></span>
                <span style="color:#a6adc8;">${item.label}:</span>
                <span style="margin-left:6px;font-weight:600;">${item.value}</span>
            </div>
        `).join('');
    }
}

function renderCpuChart(data) {
    const canvas = document.getElementById('cpu-chart');
    if (!canvas || !data) return;

    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    const padding = 40;
    const chartWidth = canvas.width - padding * 2;
    const chartHeight = canvas.height - padding * 2;
    const maxValue = 100;

    // Grid lines
    ctx.strokeStyle = '#45475a';
    ctx.lineWidth = 1;
    for (let i = 0; i <= 4; i++) {
        const y = padding + (chartHeight / 4) * i;
        ctx.beginPath();
        ctx.moveTo(padding, y);
        ctx.lineTo(canvas.width - padding, y);
        ctx.stroke();

        // Labels
        ctx.fillStyle = '#a6adc8';
        ctx.font = '11px sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(`${maxValue - (maxValue / 4) * i}%`, padding - 8, y + 4);
    }

    // Bars
    const barWidth = chartWidth / data.length * 0.6;
    const gap = chartWidth / data.length;

    data.forEach((item, index) => {
        const x = padding + gap * index + (gap - barWidth) / 2;
        const barHeight = (item.value / maxValue) * chartHeight;
        const y = padding + chartHeight - barHeight;

        // Bar
        const gradient = ctx.createLinearGradient(x, y, x, padding + chartHeight);
        gradient.addColorStop(0, '#89b4fa');
        gradient.addColorStop(1, '#74c7ec');
        ctx.fillStyle = gradient;
        ctx.fillRect(x, y, barWidth, barHeight);

        // Value on top
        ctx.fillStyle = '#cdd6f4';
        ctx.font = '10px sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(`${item.value}%`, x + barWidth / 2, y - 5);

        // Label below
        ctx.fillStyle = '#a6adc8';
        ctx.font = '10px sans-serif';
        ctx.save();
        ctx.translate(x + barWidth / 2, padding + chartHeight + 15);
        ctx.rotate(-Math.PI / 4);
        ctx.fillText(item.label, 0, 0);
        ctx.restore();
    });
}

function renderMemoryChart(data) {
    const canvas = document.getElementById('memory-chart');
    if (!canvas || !data) return;

    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    const padding = 40;
    const chartWidth = canvas.width - padding * 2;
    const chartHeight = canvas.height - padding * 2;
    const maxValue = 100;

    // Grid lines
    ctx.strokeStyle = '#45475a';
    ctx.lineWidth = 1;
    for (let i = 0; i <= 4; i++) {
        const y = padding + (chartHeight / 4) * i;
        ctx.beginPath();
        ctx.moveTo(padding, y);
        ctx.lineTo(canvas.width - padding, y);
        ctx.stroke();

        ctx.fillStyle = '#a6adc8';
        ctx.font = '11px sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(`${maxValue - (maxValue / 4) * i}%`, padding - 8, y + 4);
    }

    // Bars
    const barWidth = chartWidth / data.length * 0.6;
    const gap = chartWidth / data.length;

    data.forEach((item, index) => {
        const x = padding + gap * index + (gap - barWidth) / 2;
        const barHeight = (item.value / maxValue) * chartHeight;
        const y = padding + chartHeight - barHeight;

        // Bar
        const gradient = ctx.createLinearGradient(x, y, x, padding + chartHeight);
        gradient.addColorStop(0, '#cba6f7');
        gradient.addColorStop(1, '#b4befe');
        ctx.fillStyle = gradient;
        ctx.fillRect(x, y, barWidth, barHeight);

        // Value on top
        ctx.fillStyle = '#cdd6f4';
        ctx.font = '10px sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(`${item.value}%`, x + barWidth / 2, y - 5);

        // Label below
        ctx.fillStyle = '#a6adc8';
        ctx.font = '10px sans-serif';
        ctx.save();
        ctx.translate(x + barWidth / 2, padding + chartHeight + 15);
        ctx.rotate(-Math.PI / 4);
        ctx.fillText(item.label, 0, 0);
        ctx.restore();
    });
}

// =====================================================================
// Systems Page
// =====================================================================
async function loadSystems() {
    const container = document.getElementById('systems-table-body');
    if (!container) return;

    Dashboard.showLoading(container);

    try {
        const groupFilter = document.getElementById('filter-group')?.value || '';
        const statusFilter = document.getElementById('filter-status')?.value || '';

        let url = '/api/v1/systems';
        const params = new URLSearchParams();
        if (groupFilter) params.append('group', groupFilter);
        if (statusFilter) params.append('status', statusFilter);
        if (params.toString()) url += `?${params.toString()}`;

        const result = await Dashboard.api(url);
        const systems = result.data;

        if (systems.length === 0) {
            Dashboard.showEmpty(container, 'Không có hệ thống nào');
            return;
        }

        container.innerHTML = systems.map(system => `
            <tr>
                <td><strong>${system.code}</strong></td>
                <td>${Dashboard.escapeHtml(system.system)}</td>
                <td>${Dashboard.escapeHtml(system.name)}</td>
                <td>${Dashboard.escapeHtml(system.group)}</td>
                <td>${Dashboard.statusBadge(system.status)}</td>
                <td>${system.uptime}%</td>
                <td>${system.cpu}%</td>
                <td>${system.memory}%</td>
                <td>${Dashboard.timeAgo(system.last_checked)}</td>
            </tr>
        `).join('');

        Dashboard.updateLastUpdated();
    } catch (error) {
        Dashboard.showError(container, error.message);
    }
}

// =====================================================================
// Alerts Page
// =====================================================================
async function loadAlerts() {
    const container = document.getElementById('alerts-list');
    if (!container) return;

    Dashboard.showLoading(container);

    try {
        const severityFilter = document.getElementById('filter-severity')?.value || '';
        let url = '/api/v1/alerts?limit=50';
        if (severityFilter) url += `&severity=${severityFilter}`;

        const result = await Dashboard.api(url);
        const alerts = result.data;

        if (alerts.length === 0) {
            Dashboard.showEmpty(container, 'Không có cảnh báo nào');
            return;
        }

        container.innerHTML = alerts.map(alert => `
            <div class="alert-item ${alert.severity}">
                <div class="alert-content">
                    <div class="alert-title">
                        ${Dashboard.severityBadge(alert.severity)}
                        <span style="margin-left:8px;">${Dashboard.escapeHtml(alert.message)}</span>
                    </div>
                    <div class="alert-meta">
                        Hệ thống: <strong>${alert.system_code} - ${Dashboard.escapeHtml(alert.system_name)}</strong>
                        &nbsp;|&nbsp; Trạng thái: ${alert.status}
                    </div>
                </div>
                <div class="alert-time">${Dashboard.timeAgo(alert.timestamp)}</div>
            </div>
        `).join('');

        Dashboard.updateLastUpdated();
    } catch (error) {
        Dashboard.showError(container, error.message);
    }
}

// =====================================================================
// Activity Page
// =====================================================================
async function loadActivity() {
    const container = document.getElementById('activity-list');
    if (!container) return;

    Dashboard.showLoading(container);

    try {
        const typeFilter = document.getElementById('filter-type')?.value || '';
        let url = '/api/v1/activity?limit=100';
        if (typeFilter) url += `&type=${typeFilter}`;

        const result = await Dashboard.api(url);
        const activities = result.data;

        if (activities.length === 0) {
            Dashboard.showEmpty(container, 'Không có hoạt động nào');
            return;
        }

        container.innerHTML = activities.map(activity => `
            <div class="activity-item">
                <div class="activity-icon">${Dashboard.activityIcon(activity.type)}</div>
                <div class="activity-content">
                    <div class="activity-title">
                        <strong>${Dashboard.escapeHtml(activity.user)}</strong>
                        ${Dashboard.escapeHtml(activity.message)}
                    </div>
                    <div class="activity-meta">
                        ${Dashboard.activityLabel(activity.type)}
                        &nbsp;|&nbsp; Hệ thống: ${activity.system_code} - ${Dashboard.escapeHtml(activity.system_name)}
                    </div>
                </div>
                <div class="activity-time">${Dashboard.timeAgo(activity.timestamp)}</div>
            </div>
        `).join('');

        Dashboard.updateLastUpdated();
    } catch (error) {
        Dashboard.showError(container, error.message);
    }
}

// =====================================================================
// Navigation
// =====================================================================
function initNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            const page = item.dataset.page;
            if (page) {
                window.location.href = `/${page}`;
            }
        });
    });
}

// =====================================================================
// Logout
// =====================================================================
async function handleLogout() {
    try {
        await Dashboard.api('/api/v1/auth/logout', { method: 'POST' });
    } catch (error) {
        // Ignore errors on logout
    }
    window.location.href = '/login';
}

// =====================================================================
// Init
// =====================================================================
document.addEventListener('DOMContentLoaded', () => {
    // Login page
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }

    // Navigation
    initNavigation();

    // Logout button
    const logoutBtn = document.getElementById('logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', handleLogout);
    }

    // Page-specific init
    const body = document.body;
    const page = body.dataset.page;

    if (page === 'dashboard') {
        loadOverview();
        Dashboard.startAutoRefresh(loadOverview);
    } else if (page === 'systems') {
        loadSystems();
        Dashboard.startAutoRefresh(loadSystems);

        // Filters
        const groupFilter = document.getElementById('filter-group');
        const statusFilter = document.getElementById('filter-status');
        if (groupFilter) groupFilter.addEventListener('change', loadSystems);
        if (statusFilter) statusFilter.addEventListener('change', loadSystems);
    } else if (page === 'alerts') {
        loadAlerts();
        Dashboard.startAutoRefresh(loadAlerts);

        const severityFilter = document.getElementById('filter-severity');
        if (severityFilter) severityFilter.addEventListener('change', loadAlerts);
    } else if (page === 'activity') {
        loadActivity();
        Dashboard.startAutoRefresh(loadActivity);

        const typeFilter = document.getElementById('filter-type');
        if (typeFilter) typeFilter.addEventListener('change', loadActivity);
    }

    // Refresh button
    const refreshBtn = document.getElementById('refresh-btn');
    if (refreshBtn) {
        refreshBtn.addEventListener('click', () => {
            if (page === 'dashboard') loadOverview();
            else if (page === 'systems') loadSystems();
            else if (page === 'alerts') loadAlerts();
            else if (page === 'activity') loadActivity();
        });
    }
});
