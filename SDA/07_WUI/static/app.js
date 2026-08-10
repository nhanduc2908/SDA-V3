/* ============================================================
   SDA Web Application — app.js
   ============================================================ */

// ====================================================================
// API Client
// ====================================================================
const API = {
  _token: null,

  setToken(token) {
    this._token = token;
    if (token) {
      document.cookie = `sda_wui_session=sda-session-${token}; path=/; max-age=3600`;
    }
  },

  clearToken() {
    this._token = null;
    document.cookie = 'sda_wui_session=; path=/; max-age=0';
  },

  async request(method, path, body = null) {
    const headers = { 'Content-Type': 'application/json' };
    if (this._token) {
      headers['Authorization'] = `Bearer ${this._token}`;
    }
    const options = { method, headers };
    if (body) {
      options.body = JSON.stringify(body);
    }
    const resp = await fetch(path, options);
    return resp.json();
  },

  async login(username, password) {
    const data = await this.request('POST', '/api/v1/auth/login', { username, password });
    if (data.success) {
      this.setToken(data.access_token);
    }
    return data;
  },

  async logout() {
    await this.request('POST', '/api/v1/auth/logout');
    this.clearToken();
  },

  async getDashboard() {
    return this.request('GET', '/api/v1/dashboard');
  },

  async getSystems() {
    return this.request('GET', '/api/v1/systems');
  },

  async updateSystemStatus(code, status) {
    return this.request('PATCH', `/api/v1/systems/${code}`, { status });
  },

  async getUsers() {
    return this.request('GET', '/api/v1/users');
  },

  async createUser(data) {
    return this.request('POST', '/api/v1/users', data);
  },

  async updateUser(id, data) {
    return this.request('PUT', `/api/v1/users/${id}`, data);
  },

  async deleteUser(id) {
    const resp = await fetch(`/api/v1/users/${id}`, {
      method: 'DELETE',
      headers: { 'Authorization': `Bearer ${this._token}` }
    });
    return resp.json();
  },

  async getLogs(limit = 200, level = null) {
    let path = `/api/v1/logs?limit=${limit}`;
    if (level) path += `&level=${level}`;
    return this.request('GET', path);
  },

  async generateReport(type = 'summary') {
    return this.request('POST', '/api/v1/reports/generate', { type });
  },

  downloadCSV() {
    window.open('/api/v1/reports/export/csv', '_blank');
  }
};

// ====================================================================
// Toast Notifications
// ====================================================================
function showToast(message, type = 'success') {
  const container = document.getElementById('toast-container');
  if (!container) return;
  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  container.appendChild(toast);
  setTimeout(() => toast.remove(), 4000);
}

// ====================================================================
// Modal
// ====================================================================
function openModal(id) {
  document.getElementById(id).classList.add('active');
}

function closeModal(id) {
  document.getElementById(id).classList.remove('active');
}

// ====================================================================
// Formatters
// ====================================================================
function formatDateTime(iso) {
  if (!iso) return '-';
  const d = new Date(iso);
  return d.toLocaleString('vi-VN');
}

function statusBadge(status) {
  const map = {
    running: 'badge-running',
    stopped: 'badge-stopped',
    degraded: 'badge-degraded',
    maintenance: 'badge-maintenance',
    unknown: 'badge-unknown'
  };
  const labels = {
    running: 'Đang chạy',
    stopped: 'Dừng',
    degraded: 'Suy giảm',
    maintenance: 'Bảo trì',
    unknown: 'Không xác định'
  };
  return `<span class="badge ${map[status] || 'badge-unknown'}">${labels[status] || status}</span>`;
}

function roleBadge(role) {
  const map = { admin: 'badge-admin', manager: 'badge-manager', user: 'badge-user', viewer: 'badge-viewer' };
  return `<span class="badge ${map[role] || ''}">${role}</span>`;
}

// ====================================================================
// Login Page
// ====================================================================
async function handleLogin(event) {
  event.preventDefault();
  const username = document.getElementById('username').value.trim();
  const password = document.getElementById('password').value;
  const errorEl = document.getElementById('login-error');
  const btn = document.querySelector('#login-form .btn');

  if (!username || !password) {
    errorEl.textContent = 'Vui lòng nhập tên đăng nhập và mật khẩu';
    errorEl.style.display = 'block';
    return;
  }

  btn.disabled = true;
  btn.textContent = 'Đang đăng nhập...';
  errorEl.style.display = 'none';

  try {
    const data = await API.login(username, password);
    if (data.success) {
      window.location.href = '/dashboard';
    } else {
      errorEl.textContent = data.error?.message || 'Đăng nhập thất bại';
      errorEl.style.display = 'block';
    }
  } catch (err) {
    errorEl.textContent = 'Lỗi kết nối đến máy chủ';
    errorEl.style.display = 'block';
  } finally {
    btn.disabled = false;
    btn.textContent = 'Đăng nhập';
  }
}

// ====================================================================
// Dashboard Page
// ====================================================================
async function loadDashboard() {
  try {
    const data = await API.getDashboard();
    if (!data.success) return;

    const d = data.data;

    // KPI
    document.getElementById('total-systems').textContent = d.total_systems;
    document.getElementById('running-count').textContent = d.running_count;
    document.getElementById('degraded-count').textContent = d.degraded_count;
    document.getElementById('stopped-count').textContent = d.stopped_count;

    // Uptime, CPU, Memory
    if (document.getElementById('uptime-avg')) {
      document.getElementById('uptime-avg').textContent = d.uptime_avg + '%';
    }
    if (document.getElementById('cpu-avg')) {
      document.getElementById('cpu-avg').textContent = d.cpu_avg + '%';
    }
    if (document.getElementById('memory-avg')) {
      document.getElementById('memory-avg').textContent = d.memory_avg + '%';
    }

    // Status distribution chart (Chart.js)
    const ctx = document.getElementById('statusChart');
    if (ctx && typeof Chart !== 'undefined') {
      new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: d.status_distribution.map(s => s.label),
          datasets: [{
            data: d.status_distribution.map(s => s.value),
            backgroundColor: d.status_distribution.map(s => s.color),
            borderWidth: 0
          }]
        },
        options: {
          responsive: true,
          plugins: { legend: { position: 'bottom', labels: { color: '#94a3b8' } } }
        }
      });
    }

    // CPU by group chart
    const ctx2 = document.getElementById('cpuChart');
    if (ctx2 && typeof Chart !== 'undefined') {
      new Chart(ctx2, {
        type: 'bar',
        data: {
          labels: d.cpu_by_group.map(s => s.label),
          datasets: [{
            label: 'CPU %',
            data: d.cpu_by_group.map(s => s.value),
            backgroundColor: '#38bdf8',
            borderRadius: 4
          }]
        },
        options: {
          responsive: true,
          scales: {
            y: { beginAtZero: true, max: 100, grid: { color: '#334155' }, ticks: { color: '#94a3b8' } },
            x: { grid: { display: false }, ticks: { color: '#94a3b8' } }
          },
          plugins: { legend: { labels: { color: '#94a3b8' } } }
        }
      });
    }

    // Recent activity
    const activityEl = document.getElementById('recent-activity');
    if (activityEl && d.recent_activity) {
      activityEl.innerHTML = d.recent_activity.map(a => `
        <div class="log-line">
          <span class="log-time">${formatDateTime(a.time)}</span>
          <span class="log-level-${a.level}">[${a.level}]</span>
          <span class="log-message">${a.message}</span>
        </div>
      `).join('');
    }
  } catch (err) {
    showToast('Không thể tải dữ liệu dashboard', 'error');
  }
}

// ====================================================================
// Systems Page
// ====================================================================
async function loadSystems() {
  try {
    const data = await API.getSystems();
    if (!data.success) return;

    const tbody = document.querySelector('#systems-table tbody');
    if (!tbody) return;

    tbody.innerHTML = data.data.map(s => `
      <tr>
        <td>${s.code}</td>
        <td><strong>${s.system}</strong></td>
        <td>${s.name}</td>
        <td>${s.group}</td>
        <td>${statusBadge(s.status)}</td>
        <td>${s.uptime}%</td>
        <td>${s.cpu}%</td>
        <td>${s.memory}%</td>
        <td>
          <select class="status-select" data-code="${s.code}" onchange="changeSystemStatus(this)">
            <option value="running" ${s.status === 'running' ? 'selected' : ''}>Đang chạy</option>
            <option value="stopped" ${s.status === 'stopped' ? 'selected' : ''}>Dừng</option>
            <option value="degraded" ${s.status === 'degraded' ? 'selected' : ''}>Suy giảm</option>
            <option value="maintenance" ${s.status === 'maintenance' ? 'selected' : ''}>Bảo trì</option>
          </select>
        </td>
      </tr>
    `).join('');
  } catch (err) {
    showToast('Không thể tải danh sách hệ thống', 'error');
  }
}

async function changeSystemStatus(select) {
  const code = select.dataset.code;
  const status = select.value;
  try {
    const data = await API.updateSystemStatus(code, status);
    if (data.success) {
      showToast(`Đã cập nhật trạng thái hệ thống ${code}`, 'success');
    } else {
      showToast(data.message || 'Cập nhật thất bại', 'error');
    }
  } catch (err) {
    showToast('Lỗi cập nhật trạng thái', 'error');
  }
}

// ====================================================================
// Users Page
// ====================================================================
async function loadUsers() {
  try {
    const data = await API.getUsers();
    if (!data.success) return;

    const tbody = document.querySelector('#users-table tbody');
    if (!tbody) return;

    tbody.innerHTML = data.data.map(u => `
      <tr>
        <td>${u.id}</td>
        <td>${u.username}</td>
        <td>${u.full_name}</td>
        <td>${u.email}</td>
        <td>${roleBadge(u.role)}</td>
        <td>${u.is_active ? '<span style="color:#22c55e">Hoạt động</span>' : '<span style="color:#ef4444">Vô hiệu</span>'}</td>
        <td>${formatDateTime(u.last_login)}</td>
        <td>
          <button class="btn btn-outline btn-sm" onclick="editUser(${u.id})">Sửa</button>
          <button class="btn btn-danger btn-sm" onclick="deleteUser(${u.id})">Xóa</button>
        </td>
      </tr>
    `).join('');
  } catch (err) {
    showToast('Không thể tải danh sách người dùng', 'error');
  }
}

async function deleteUser(id) {
  if (!confirm('Xác nhận xóa người dùng này?')) return;
  try {
    const data = await API.deleteUser(id);
    if (data.success) {
      showToast('Đã xóa người dùng', 'success');
      loadUsers();
    } else {
      showToast(data.message || 'Xóa thất bại', 'error');
    }
  } catch (err) {
    showToast('Lỗi xóa người dùng', 'error');
  }
}

function editUser(id) {
  showToast(`Chức năng sửa user #${id} đang phát triển`, 'warning');
}

// ====================================================================
// Logs Page
// ====================================================================
async function loadLogs() {
  const limit = document.getElementById('log-limit')?.value || 200;
  const level = document.getElementById('log-level')?.value || '';

  try {
    const data = await API.getLogs(parseInt(limit), level || null);
    if (!data.success) return;

    const container = document.getElementById('log-container');
    if (!container) return;

    container.innerHTML = data.data.map(log => {
      const ts = new Date(log.timestamp);
      const time = ts.toLocaleString('vi-VN');
      return `<div class="log-line">
        <span class="log-time">${time}</span>
        <span class="log-level-${log.level}">[${log.level}]</span>
        <span class="log-module">[${log.module}]</span>
        <span class="log-message">${log.message}</span>
      </div>`;
    }).join('');
  } catch (err) {
    showToast('Không thể tải log', 'error');
  }
}

// ====================================================================
// Reports Page
// ====================================================================
async function generateReport() {
  const type = document.getElementById('report-type')?.value || 'summary';
  try {
    const data = await API.generateReport(type);
    if (data.success) {
      showToast(`Đã tạo báo cáo #${data.data.id}`, 'success');
    } else {
      showToast(data.message || 'Tạo báo cáo thất bại', 'error');
    }
  } catch (err) {
    showToast('Lỗi tạo báo cáo', 'error');
  }
}

// ====================================================================
// Initialization
// ====================================================================
document.addEventListener('DOMContentLoaded', function () {
  const path = window.location.pathname;

  // Highlight active nav
  document.querySelectorAll('.sidebar-nav a').forEach(a => {
    if (a.getAttribute('href') === path) {
      a.classList.add('active');
    }
  });

  // Page-specific loaders
  if (path === '/dashboard') loadDashboard();
  if (path === '/systems') loadSystems();
  if (path === '/users') loadUsers();
  if (path === '/logs') loadLogs();

  // Logout
  const logoutBtn = document.getElementById('logout-btn');
  if (logoutBtn) {
    logoutBtn.addEventListener('click', async (e) => {
      e.preventDefault();
      await API.logout();
      window.location.href = '/login';
    });
  }

  // Auto-refresh dashboard every 30s
  if (path === '/dashboard') {
    setInterval(loadDashboard, 30000);
  }
});
