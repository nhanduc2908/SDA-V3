/**
 * API Client — Cung cấp dữ liệu cho Mobile Application SDA.
 *
 * - Nếu có backend API (api_url khả dụng) -> gọi HTTP (axios).
 * - Nếu không khả dụng -> tự động sử dụng chế độ demo (offline).
 */

import axios from 'axios';

import {
  ALERT_SEVERITIES,
  DEMO_USERS,
  DEFAULT_API_URL,
  SYSTEM_STATUS,
  SYSTEMS,
  ActivityType,
  SystemStatus,
} from '../constants';

class ApiClient {
  constructor(apiUrl = DEFAULT_API_URL) {
    this._baseUrl = apiUrl.replace(/\/+$/, '');
    this._token = null;
    this._user = null;
    this._demoMode = false;
    this._http = axios.create({
      baseURL: this._baseUrl,
      timeout: 5000,
    });
  }

  // ------------------------------------------------------------------
  // Properties
  // ------------------------------------------------------------------
  get isDemoMode() {
    return this._demoMode;
  }

  get currentUser() {
    return this._user;
  }

  get token() {
    return this._token;
  }

  setBaseUrl(url) {
    this._baseUrl = url.replace(/\/+$/, '');
    this._http = axios.create({
      baseURL: this._baseUrl,
      timeout: 5000,
    });
  }

  // ------------------------------------------------------------------
  // Xác thực
  // ------------------------------------------------------------------
  async login(username, password) {
    // Thử gọi API thật
    if (!this._demoMode) {
      try {
        const resp = await this._http.post('/api/v1/auth/login', {
          username,
          password,
        });
        if (resp.status === 200) {
          const data = resp.data;
          this._token = data.access_token;
          this._user = data.user;
          return data;
        }
      } catch (error) {
        if (error.response && error.response.status === 401) {
          throw new Error('Tên đăng nhập hoặc mật khẩu không đúng');
        }
        // Không kết nối được -> chuyển sang demo
        this._demoMode = true;
      }
    }

    // Chế độ demo
    return this._demoLogin(username, password);
  }

  _demoLogin(username, password) {
    const userInfo = DEMO_USERS[username];
    if (userInfo && userInfo.password === password) {
      this._token = `demo-token-${username}`;
      this._user = {
        username,
        full_name: userInfo.full_name,
        email: userInfo.email,
        role: userInfo.role,
        is_active: userInfo.is_active,
      };
      this._demoMode = true;
      return {
        success: true,
        access_token: this._token,
        user: this._user,
        demo_mode: true,
      };
    }
    throw new Error('Tên đăng nhập hoặc mật khẩu không đúng');
  }

  async logout() {
    if (!this._demoMode && this._token) {
      try {
        await this._http.post(
          '/api/v1/auth/logout',
          {},
          {headers: {Authorization: `Bearer ${this._token}`}},
        );
      } catch (error) {
        // Bỏ qua lỗi
      }
    }
    this._token = null;
    this._user = null;
  }

  // ------------------------------------------------------------------
  // Hệ thống (44 systems)
  // ------------------------------------------------------------------
  async getSystems() {
    if (!this._demoMode && this._token) {
      try {
        const resp = await this._http.get('/api/v1/systems', {
          headers: {Authorization: `Bearer ${this._token}`},
        });
        if (resp.status === 200) {
          return resp.data.data || [];
        }
      } catch (error) {
        this._demoMode = true;
      }
    }
    return this._demoSystems();
  }

  _demoSystems() {
    return SYSTEMS.map(([code, sysCode, group, desc], index) => {
      const status = SYSTEM_STATUS[index % SYSTEM_STATUS.length];
      return {
        code,
        system: sysCode,
        name: `${sysCode} System`,
        group,
        description: desc,
        status,
        uptime: Number((95 + ((index * 7) % 49) / 10).toFixed(2)),
        cpu: Number((10 + ((index * 13) % 75)).toFixed(1)),
        memory: Number((20 + ((index * 17) % 70)).toFixed(1)),
        last_checked: new Date().toISOString(),
      };
    });
  }

  async updateSystemStatus(systemCode, newStatus) {
    const valid = Object.values(SystemStatus);
    if (!valid.includes(newStatus)) {
      throw new Error(`Trạng thái không hợp lệ: ${newStatus}`);
    }

    if (!this._demoMode && this._token) {
      try {
        const resp = await this._http.patch(
          `/api/v1/systems/${systemCode}`,
          {status: newStatus},
          {headers: {Authorization: `Bearer ${this._token}`}},
        );
        if (resp.status === 200) {
          return resp.data.data || {};
        }
      } catch (error) {
        // Bỏ qua, dùng demo
      }
    }

    return {
      code: systemCode,
      status: newStatus,
      updated_at: new Date().toISOString(),
    };
  }

  // ------------------------------------------------------------------
  // Tổng quan (Overview)
  // ------------------------------------------------------------------
  async getOverview() {
    if (!this._demoMode && this._token) {
      try {
        const resp = await this._http.get('/api/v1/overview', {
          headers: {Authorization: `Bearer ${this._token}`},
        });
        if (resp.status === 200) {
          return resp.data.data || {};
        }
      } catch (error) {
        // Bỏ qua, dùng demo
      }
    }
    return this._demoOverview();
  }

  _demoOverview() {
    const systems = this._demoSystems();

    const running = systems.filter(s => s.status === SystemStatus.RUNNING).length;
    const degraded = systems.filter(s => s.status === SystemStatus.DEGRADED).length;
    const stopped = systems.filter(s => s.status === SystemStatus.STOPPED).length;
    const maintenance = systems.filter(s => s.status === SystemStatus.MAINTENANCE).length;
    const unknown = systems.filter(s => s.status === SystemStatus.UNKNOWN).length;

    const uptimeAvg = Number(
      (systems.reduce((sum, s) => sum + s.uptime, 0) / systems.length).toFixed(2),
    );
    const cpuAvg = Number(
      (systems.reduce((sum, s) => sum + s.cpu, 0) / systems.length).toFixed(1),
    );
    const memoryAvg = Number(
      (systems.reduce((sum, s) => sum + s.memory, 0) / systems.length).toFixed(1),
    );

    return {
      total_systems: systems.length,
      running_count: running,
      degraded_count: degraded,
      stopped_count: stopped,
      maintenance_count: maintenance,
      unknown_count: unknown,
      uptime_avg: uptimeAvg,
      cpu_avg: cpuAvg,
      memory_avg: memoryAvg,
      last_updated: new Date().toISOString(),
    };
  }

  // ------------------------------------------------------------------
  // Cảnh báo (Alerts)
  // ------------------------------------------------------------------
  async getAlerts(limit = 50, severity = null) {
    if (!this._demoMode && this._token) {
      try {
        const params = {limit};
        if (severity) {
          params.severity = severity;
        }
        const resp = await this._http.get('/api/v1/alerts', {
          params,
          headers: {Authorization: `Bearer ${this._token}`},
        });
        if (resp.status === 200) {
          return resp.data.data || [];
        }
      } catch (error) {
        // Bỏ qua, dùng demo
      }
    }
    return this._demoAlerts(limit, severity);
  }

  _demoAlerts(limit = 50, severity = null) {
    const systems = this._demoSystems();
    const messages = [
      'CPU sử dụng cao vượt ngưỡng',
      'Memory gần đầy',
      'Dịch vụ không phản hồi',
      'Kết nối database bị gián đoạn',
      'Tốc độ phản hồi chậm',
      'Lỗi xác thực liên tiếp',
      'Đồng bộ dữ liệu thất bại',
      'Sao lưu không hoàn tất',
    ];

    const alerts = [];
    const count = Math.min(limit, 30);
    for (let i = 0; i < count; i++) {
      const ts = new Date(Date.now() - i * 7 * 60 * 1000 - (i % 3) * 60 * 60 * 1000);
      const alertSeverity = ALERT_SEVERITIES[i % ALERT_SEVERITIES.length];
      const system = systems[i % systems.length];
      alerts.push({
        id: i + 1,
        timestamp: ts.toISOString(),
        severity: alertSeverity,
        system_code: system.code,
        system_name: system.system,
        message: messages[i % messages.length],
        status: i < 10 ? 'active' : 'resolved',
      });
    }

    if (severity) {
      return alerts.filter(a => a.severity === severity);
    }
    return alerts;
  }

  // ------------------------------------------------------------------
  // Hoạt động (Activity)
  // ------------------------------------------------------------------
  async getActivity(limit = 100, activityType = null) {
    if (!this._demoMode && this._token) {
      try {
        const params = {limit};
        if (activityType) {
          params.type = activityType;
        }
        const resp = await this._http.get('/api/v1/activity', {
          params,
          headers: {Authorization: `Bearer ${this._token}`},
        });
        if (resp.status === 200) {
          return resp.data.data || [];
        }
      } catch (error) {
        // Bỏ qua, dùng demo
      }
    }
    return this._demoActivity(limit, activityType);
  }

  _demoActivity(limit = 100, activityType = null) {
    const systems = this._demoSystems();
    const users = ['admin', 'user', 'manager', 'viewer'];
    const messages = [
      'Đăng nhập hệ thống',
      'Cập nhật trạng thái hệ thống',
      'Tạo cảnh báo mới',
      'Giải quyết cảnh báo',
      'Thay đổi cấu hình',
      'Đồng bộ dữ liệu',
      'Sao lưu dữ liệu',
      'Xuất báo cáo',
    ];
    const types = Object.values(ActivityType);

    const activities = [];
    const count = Math.min(limit, 50);
    for (let i = 0; i < count; i++) {
      const ts = new Date(Date.now() - i * 3 * 60 * 1000 - i * 15 * 1000);
      const actType = types[i % types.length];
      const system = systems[i % systems.length];
      activities.push({
        id: i + 1,
        timestamp: ts.toISOString(),
        type: actType,
        user: users[i % users.length],
        system_code: system.code,
        system_name: system.system,
        message: messages[i % messages.length],
      });
    }

    if (activityType) {
      return activities.filter(a => a.type === activityType);
    }
    return activities;
  }
}

// Singleton instance
export const apiClient = new ApiClient();
