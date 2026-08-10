/**
 * Example Usage — Ví dụ sử dụng Mobile Application SDA.
 *
 * Hướng dẫn cách sử dụng API client và các service trong ứng dụng.
 */

import {apiClient} from '../src/services/api';
import {authService} from '../src/services/auth';
import {
  SYSTEMS,
  SystemStatus,
  AlertSeverity,
  ActivityType,
  DEMO_USERS,
} from '../src/constants';

/**
 * Ví dụ 1: Đăng nhập và lấy thông tin người dùng.
 */
async function exampleLogin() {
  console.log('=== Ví dụ 1: Đăng nhập ===');

  // Đăng nhập với tài khoản admin
  const result = await authService.login('admin', 'admin123');
  console.log('Đăng nhập thành công:', result.user.full_name);
  console.log('Vai trò:', result.user.role);
  console.log('Chế độ demo:', result.demo_mode ? 'Có' : 'Không');

  // Kiểm tra trạng thái xác thực
  const isAuth = await authService.isAuthenticated();
  console.log('Đã xác thực:', isAuth);

  // Lấy thông tin người dùng
  const user = await authService.getUser();
  console.log('Người dùng hiện tại:', user.username);

  // Đăng xuất
  await authService.logout();
  console.log('Đã đăng xuất');
}

/**
 * Ví dụ 2: Lấy danh sách 44 hệ thống.
 */
async function exampleGetSystems() {
  console.log('\n=== Ví dụ 2: Danh sách hệ thống ===');

  await authService.login('admin', 'admin123');
  const systems = await apiClient.getSystems();

  console.log(`Tổng số hệ thống: ${systems.length}`);
  console.log('5 hệ thống đầu tiên:');
  systems.slice(0, 5).forEach(system => {
    console.log(
      `  [${system.code}] ${system.system} - ${system.status} (CPU: ${system.cpu}%, RAM: ${system.memory}%)`,
    );
  });

  // Lọc hệ thống đang chạy
  const running = systems.filter(s => s.status === SystemStatus.RUNNING);
  console.log(`Hệ thống đang chạy: ${running.length}`);

  await authService.logout();
}

/**
 * Ví dụ 3: Lấy tổng quan hệ thống.
 */
async function exampleGetOverview() {
  console.log('\n=== Ví dụ 3: Tổng quan hệ thống ===');

  await authService.login('admin', 'admin123');
  const overview = await apiClient.getOverview();

  console.log('Tổng hệ thống:', overview.total_systems);
  console.log('Đang chạy:', overview.running_count);
  console.log('Suy giảm:', overview.degraded_count);
  console.log('Đã dừng:', overview.stopped_count);
  console.log('Bảo trì:', overview.maintenance_count);
  console.log('Uptime trung bình:', `${overview.uptime_avg}%`);
  console.log('CPU trung bình:', `${overview.cpu_avg}%`);
  console.log('RAM trung bình:', `${overview.memory_avg}%`);

  await authService.logout();
}

/**
 * Ví dụ 4: Lấy danh sách cảnh báo.
 */
async function exampleGetAlerts() {
  console.log('\n=== Ví dụ 4: Cảnh báo ===');

  await authService.login('admin', 'admin123');

  // Lấy tất cả cảnh báo
  const allAlerts = await apiClient.getAlerts(10);
  console.log(`Tổng cảnh báo (10): ${allAlerts.length}`);

  // Lọc theo mức độ nghiêm trọng
  const criticalAlerts = await apiClient.getAlerts(50, AlertSeverity.CRITICAL);
  console.log(`Cảnh báo nghiêm trọng: ${criticalAlerts.length}`);

  // Hiển thị 3 cảnh báo đầu tiên
  allAlerts.slice(0, 3).forEach(alert => {
    console.log(
      `  [${alert.severity}] ${alert.system_name}: ${alert.message} (${alert.timestamp})`,
    );
  });

  await authService.logout();
}

/**
 * Ví dụ 5: Lấy danh sách hoạt động.
 */
async function exampleGetActivity() {
  console.log('\n=== Ví dụ 5: Hoạt động ===');

  await authService.login('admin', 'admin123');

  // Lấy tất cả hoạt động
  const allActivities = await apiClient.getActivity(10);
  console.log(`Tổng hoạt động (10): ${allActivities.length}`);

  // Lọc theo loại đăng nhập
  const loginActivities = await apiClient.getActivity(50, ActivityType.LOGIN);
  console.log(`Hoạt động đăng nhập: ${loginActivities.length}`);

  // Hiển thị 3 hoạt động đầu tiên
  allActivities.slice(0, 3).forEach(activity => {
    console.log(
      `  [${activity.type}] ${activity.user}: ${activity.message} (${activity.timestamp})`,
    );
  });

  await authService.logout();
}

/**
 * Ví dụ 6: Cập nhật trạng thái hệ thống.
 */
async function exampleUpdateSystem() {
  console.log('\n=== Ví dụ 6: Cập nhật trạng thái hệ thống ===');

  await authService.login('admin', 'admin123');

  // Cập nhật hệ thống 01 sang trạng thái bảo trì
  const result = await apiClient.updateSystemStatus('01', SystemStatus.MAINTENANCE);
  console.log('Cập nhật thành công:', result);

  await authService.logout();
}

/**
 * Ví dụ 7: Sử dụng hằng số.
 */
function exampleConstants() {
  console.log('\n=== Ví dụ 7: Hằng số ===');

  console.log('Tên ứng dụng:', 'SDA Mobile');
  console.log('Tổng số hệ thống:', SYSTEMS.length);

  // Tìm hệ thống GUI
  const gui = SYSTEMS.find(s => s[1] === 'GUI');
  console.log('Hệ thống GUI:', gui);

  // Tài khoản demo
  console.log('Tài khoản admin:', DEMO_USERS.admin.email);
  console.log('Tài khoản user:', DEMO_USERS.user.email);
}

/**
 * Chạy tất cả ví dụ.
 */
async function runAllExamples() {
  console.log('🚀 Bắt đầu chạy ví dụ Mobile Application SDA\n');

  await exampleLogin();
  await exampleGetSystems();
  await exampleGetOverview();
  await exampleGetAlerts();
  await exampleGetActivity();
  await exampleUpdateSystem();
  exampleConstants();

  console.log('\n✅ Hoàn thành tất cả ví dụ!');
}

// Chạy khi được gọi trực tiếp
if (require.main === module) {
  runAllExamples().catch(error => {
    console.error('Lỗi khi chạy ví dụ:', error);
    process.exit(1);
  });
}

export {
  exampleLogin,
  exampleGetSystems,
  exampleGetOverview,
  exampleGetAlerts,
  exampleGetActivity,
  exampleUpdateSystem,
  exampleConstants,
  runAllExamples,
};
