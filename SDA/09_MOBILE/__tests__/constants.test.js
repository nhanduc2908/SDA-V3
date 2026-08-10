/**
 * Tests — Kiểm thử hằng số cho Mobile Application SDA.
 */

import {
  APP_NAME,
  APP_VERSION,
  SYSTEMS,
  SYSTEM_STATUS,
  ALERT_SEVERITIES,
  ACTIVITY_TYPES,
  DEMO_USERS,
  SystemStatus,
  UserRole,
  AlertSeverity,
  ActivityType,
  STATUS_COLORS,
  SEVERITY_COLORS,
} from '../src/constants';

describe('Constants', () => {
  test('APP_NAME and APP_VERSION', () => {
    expect(APP_NAME).toBe('SDA Mobile');
    expect(APP_VERSION).toBe('1.0.0');
  });

  test('SYSTEMS contains 44 systems', () => {
    expect(SYSTEMS).toHaveLength(44);
  });

  test('SYSTEMS has correct structure', () => {
    const first = SYSTEMS[0];
    expect(first).toHaveLength(4);
    expect(first[0]).toBe('01');
    expect(first[1]).toBe('CORE');
    expect(first[2]).toBe('Hệ thống lõi');
  });

  test('SYSTEMS includes GUI system', () => {
    const gui = SYSTEMS.find(s => s[1] === 'GUI');
    expect(gui).toBeDefined();
    expect(gui[0]).toBe('06');
    expect(gui[3]).toContain('PySide6');
  });

  test('SYSTEM_STATUS contains all statuses', () => {
    expect(SYSTEM_STATUS).toContain(SystemStatus.RUNNING);
    expect(SYSTEM_STATUS).toContain(SystemStatus.STOPPED);
    expect(SYSTEM_STATUS).toContain(SystemStatus.DEGRADED);
    expect(SYSTEM_STATUS).toContain(SystemStatus.MAINTENANCE);
    expect(SYSTEM_STATUS).toContain(SystemStatus.UNKNOWN);
  });

  test('ALERT_SEVERITIES contains all severities', () => {
    expect(ALERT_SEVERITIES).toContain(AlertSeverity.CRITICAL);
    expect(ALERT_SEVERITIES).toContain(AlertSeverity.HIGH);
    expect(ALERT_SEVERITIES).toContain(AlertSeverity.MEDIUM);
    expect(ALERT_SEVERITIES).toContain(AlertSeverity.LOW);
    expect(ALERT_SEVERITIES).toContain(AlertSeverity.INFO);
  });

  test('ACTIVITY_TYPES contains all activity types', () => {
    expect(ACTIVITY_TYPES).toContain(ActivityType.LOGIN);
    expect(ACTIVITY_TYPES).toContain(ActivityType.LOGOUT);
    expect(ACTIVITY_TYPES).toContain(ActivityType.SYSTEM_UPDATE);
    expect(ACTIVITY_TYPES).toContain(ActivityType.ALERT_CREATED);
    expect(ACTIVITY_TYPES).toContain(ActivityType.ALERT_RESOLVED);
    expect(ACTIVITY_TYPES).toContain(ActivityType.CONFIG_CHANGE);
    expect(ACTIVITY_TYPES).toContain(ActivityType.DATA_SYNC);
    expect(ACTIVITY_TYPES).toContain(ActivityType.BACKUP);
  });

  test('DEMO_USERS has admin and user', () => {
    expect(DEMO_USERS.admin).toBeDefined();
    expect(DEMO_USERS.admin.password).toBe('admin123');
    expect(DEMO_USERS.admin.role).toBe(UserRole.ADMIN);
    expect(DEMO_USERS.user).toBeDefined();
    expect(DEMO_USERS.user.password).toBe('user123');
    expect(DEMO_USERS.user.role).toBe(UserRole.USER);
  });

  test('STATUS_COLORS has colors for all statuses', () => {
    SYSTEM_STATUS.forEach(status => {
      expect(STATUS_COLORS[status]).toBeDefined();
    });
  });

  test('SEVERITY_COLORS has colors for all severities', () => {
    ALERT_SEVERITIES.forEach(severity => {
      expect(SEVERITY_COLORS[severity]).toBeDefined();
    });
  });
});
