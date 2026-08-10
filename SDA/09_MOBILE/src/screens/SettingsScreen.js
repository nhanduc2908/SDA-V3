/**
 * SettingsScreen — Màn hình cài đặt cho Mobile Application SDA.
 */

import React, {useState} from 'react';
import {
  Text,
  View,
  ScrollView,
  StyleSheet,
  TextInput,
  TouchableOpacity,
  Switch,
} from 'react-native';

import {APP_VERSION, DEFAULT_API_URL} from '../constants';
import {apiClient} from '../services/api';
import {colors} from '../theme/colors';

const SettingsScreen = ({user, onLogout}) => {
  const [apiUrl, setApiUrl] = useState(DEFAULT_API_URL);
  const [notifications, setNotifications] = useState(true);
  const [autoRefresh, setAutoRefresh] = useState(true);
  const [darkMode, setDarkMode] = useState(true);
  const [saved, setSaved] = useState(false);

  const handleSave = () => {
    apiClient.setBaseUrl(apiUrl);
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  };

  const handleLogout = async () => {
    await onLogout();
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      {/* User info */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Thông tin người dùng</Text>
        <View style={styles.userRow}>
          <View style={styles.avatar}>
            <Text style={styles.avatarText}>
              {(user?.full_name || user?.username || 'U').charAt(0).toUpperCase()}
            </Text>
          </View>
          <View style={styles.userInfo}>
            <Text style={styles.userName}>{user?.full_name || 'Người dùng'}</Text>
            <Text style={styles.userEmail}>{user?.email || 'N/A'}</Text>
            <Text style={styles.userRole}>Vai trò: {user?.role || 'user'}</Text>
          </View>
        </View>
      </View>

      {/* API settings */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Cấu hình API</Text>
        <Text style={styles.label}>API URL</Text>
        <TextInput
          style={styles.input}
          value={apiUrl}
          onChangeText={setApiUrl}
          placeholder="http://localhost:8000"
          placeholderTextColor={colors.textMuted}
          autoCapitalize="none"
          autoCorrect={false}
          testID="api-url-input"
        />
        <TouchableOpacity style={styles.button} onPress={handleSave} testID="save-settings">
          <Text style={styles.buttonText}>Lưu cấu hình</Text>
        </TouchableOpacity>
        {saved ? <Text style={styles.savedText}>Đã lưu cấu hình!</Text> : null}
      </View>

      {/* Preferences */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Tùy chọn</Text>

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>Thông báo</Text>
            <Text style={styles.settingDesc}>Nhận thông báo cảnh báo</Text>
          </View>
          <Switch
            value={notifications}
            onValueChange={setNotifications}
            trackColor={{false: colors.surfaceLight, true: colors.primary}}
            thumbColor={colors.white}
          />
        </View>

        <View style={styles.separator} />

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>Tự động làm mới</Text>
            <Text style={styles.settingDesc}>Tự động cập nhật dữ liệu</Text>
          </View>
          <Switch
            value={autoRefresh}
            onValueChange={setAutoRefresh}
            trackColor={{false: colors.surfaceLight, true: colors.primary}}
            thumbColor={colors.white}
          />
        </View>

        <View style={styles.separator} />

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>Chế độ tối</Text>
            <Text style={styles.settingDesc}>Sử dụng giao diện tối</Text>
          </View>
          <Switch
            value={darkMode}
            onValueChange={setDarkMode}
            trackColor={{false: colors.surfaceLight, true: colors.primary}}
            thumbColor={colors.white}
          />
        </View>
      </View>

      {/* About */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Thông tin ứng dụng</Text>
        <View style={styles.aboutRow}>
          <Text style={styles.aboutLabel}>Tên ứng dụng</Text>
          <Text style={styles.aboutValue}>SDA Mobile</Text>
        </View>
        <View style={styles.aboutRow}>
          <Text style={styles.aboutLabel}>Phiên bản</Text>
          <Text style={styles.aboutValue}>v{APP_VERSION}</Text>
        </View>
        <View style={styles.aboutRow}>
          <Text style={styles.aboutLabel}>Chế độ</Text>
          <Text style={styles.aboutValue}>
            {apiClient.isDemoMode ? 'Demo (offline)' : 'Kết nối API'}
          </Text>
        </View>
      </View>

      {/* Logout */}
      <TouchableOpacity
        style={styles.logoutButton}
        onPress={handleLogout}
        testID="logout-button">
        <Text style={styles.logoutText}>Đăng xuất</Text>
      </TouchableOpacity>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  content: {
    padding: 16,
    paddingBottom: 32,
  },
  card: {
    backgroundColor: colors.surface,
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderWidth: 1,
    borderColor: colors.border,
  },
  cardTitle: {
    fontSize: 16,
    fontWeight: '600',
    color: colors.text,
    marginBottom: 12,
  },
  userRow: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  avatar: {
    width: 48,
    height: 48,
    borderRadius: 24,
    backgroundColor: colors.primary,
    alignItems: 'center',
    justifyContent: 'center',
    marginRight: 12,
  },
  avatarText: {
    fontSize: 20,
    fontWeight: '700',
    color: colors.textOnPrimary,
  },
  userInfo: {
    flex: 1,
  },
  userName: {
    fontSize: 16,
    fontWeight: '600',
    color: colors.text,
  },
  userEmail: {
    fontSize: 13,
    color: colors.textSecondary,
    marginTop: 2,
  },
  userRole: {
    fontSize: 12,
    color: colors.textMuted,
    marginTop: 2,
  },
  label: {
    fontSize: 13,
    fontWeight: '600',
    color: colors.textSecondary,
    marginBottom: 6,
  },
  input: {
    backgroundColor: colors.surfaceLight,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: colors.border,
    paddingVertical: 10,
    paddingHorizontal: 12,
    fontSize: 14,
    color: colors.text,
    marginBottom: 12,
  },
  button: {
    backgroundColor: colors.primary,
    borderRadius: 8,
    paddingVertical: 10,
    alignItems: 'center',
  },
  buttonText: {
    color: colors.textOnPrimary,
    fontSize: 14,
    fontWeight: '600',
  },
  savedText: {
    color: colors.success,
    fontSize: 12,
    marginTop: 8,
    textAlign: 'center',
  },
  settingRow: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    paddingVertical: 4,
  },
  settingInfo: {
    flex: 1,
    marginRight: 12,
  },
  settingLabel: {
    fontSize: 14,
    fontWeight: '600',
    color: colors.text,
  },
  settingDesc: {
    fontSize: 12,
    color: colors.textMuted,
    marginTop: 2,
  },
  separator: {
    height: 1,
    backgroundColor: colors.border,
    marginVertical: 8,
  },
  aboutRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    paddingVertical: 4,
  },
  aboutLabel: {
    fontSize: 13,
    color: colors.textSecondary,
  },
  aboutValue: {
    fontSize: 13,
    color: colors.text,
    fontWeight: '500',
  },
  logoutButton: {
    backgroundColor: 'rgba(243, 139, 168, 0.15)',
    borderRadius: 8,
    paddingVertical: 14,
    alignItems: 'center',
    borderWidth: 1,
    borderColor: colors.danger,
    marginTop: 4,
  },
  logoutText: {
    color: colors.danger,
    fontSize: 15,
    fontWeight: '600',
  },
});

export default SettingsScreen;
