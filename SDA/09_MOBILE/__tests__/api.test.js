/**
 * Tests — Kiểm thử API client cho Mobile Application SDA.
 */

import {apiClient} from '../src/services/api';
import {SystemStatus, AlertSeverity, ActivityType} from '../src/constants';

describe('ApiClient', () => {
  beforeEach(() => {
    // Reset trạng thái
    apiClient._token = null;
    apiClient._user = null;
    apiClient._demoMode = false;
  });

  test('login with valid admin credentials', async () => {
    const result = await apiClient.login('admin', 'admin123');
    expect(result.success).toBe(true);
    expect(result.user.username).toBe('admin');
    expect(result.user.role).toBe('admin');
    expect(apiClient.isDemoMode).toBe(true);
  });

  test('login with valid user credentials', async () => {
    const result = await apiClient.login('user', 'user123');
    expect(result.success).toBe(true);
    expect(result.user.username).toBe('user');
    expect(result.user.role).toBe('user');
  });

  test('login with invalid credentials throws error', async () => {
    await expect(apiClient.login('admin', 'wrong')).rejects.toThrow(
      'Tên đăng nhập hoặc mật khẩu không đúng',
    );
  });

  test('getSystems returns 44 systems in demo mode', async () => {
    await apiClient.login('admin', 'admin123');
    const systems = await apiClient.getSystems();
    expect(systems).toHaveLength(44);
    expect(systems[0]).toHaveProperty('code');
    expect(systems[0]).toHaveProperty('system');
    expect(systems[0]).toHaveProperty('status');
  });

  test('getOverview returns overview data', async () => {
    await apiClient.login('admin', 'admin123');
    const overview = await apiClient.getOverview();
    expect(overview.total_systems).toBe(44);
    expect(overview).toHaveProperty('running_count');
    expect(overview).toHaveProperty('degraded_count');
    expect(overview).toHaveProperty('stopped_count');
    expect(overview).toHaveProperty('uptime_avg');
  });

  test('getAlerts returns alerts', async () => {
    await apiClient.login('admin', 'admin123');
    const alerts = await apiClient.getAlerts(10);
    expect(alerts.length).toBeGreaterThan(0);
    expect(alerts[0]).toHaveProperty('severity');
    expect(alerts[0]).toHaveProperty('message');
  });

  test('getAlerts filters by severity', async () => {
    await apiClient.login('admin', 'admin123');
    const alerts = await apiClient.getAlerts(50, AlertSeverity.CRITICAL);
    alerts.forEach(alert => {
      expect(alert.severity).toBe(AlertSeverity.CRITICAL);
    });
  });

  test('getActivity returns activities', async () => {
    await apiClient.login('admin', 'admin123');
    const activities = await apiClient.getActivity(10);
    expect(activities.length).toBeGreaterThan(0);
    expect(activities[0]).toHaveProperty('type');
    expect(activities[0]).toHaveProperty('user');
  });

  test('getActivity filters by type', async () => {
    await apiClient.login('admin', 'admin123');
    const activities = await apiClient.getActivity(50, ActivityType.LOGIN);
    activities.forEach(activity => {
      expect(activity.type).toBe(ActivityType.LOGIN);
    });
  });

  test('updateSystemStatus with valid status', async () => {
    await apiClient.login('admin', 'admin123');
    const result = await apiClient.updateSystemStatus('01', SystemStatus.MAINTENANCE);
    expect(result.code).toBe('01');
    expect(result.status).toBe(SystemStatus.MAINTENANCE);
  });

  test('updateSystemStatus with invalid status throws error', async () => {
    await apiClient.login('admin', 'admin123');
    await expect(apiClient.updateSystemStatus('01', 'invalid')).rejects.toThrow(
      'Trạng thái không hợp lệ',
    );
  });

  test('logout clears session', async () => {
    await apiClient.login('admin', 'admin123');
    await apiClient.logout();
    expect(apiClient.token).toBeNull();
    expect(apiClient.currentUser).toBeNull();
  });
});
