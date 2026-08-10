/**
 * ActivityCard — Hiển thị thông tin một hoạt động.
 */

import React from 'react';
import {Text, View, StyleSheet} from 'react-native';

import {ActivityType} from '../constants';
import {colors} from '../theme/colors';

const TYPE_LABELS = {
  [ActivityType.LOGIN]: 'Đăng nhập',
  [ActivityType.LOGOUT]: 'Đăng xuất',
  [ActivityType.SYSTEM_UPDATE]: 'Cập nhật hệ thống',
  [ActivityType.ALERT_CREATED]: 'Tạo cảnh báo',
  [ActivityType.ALERT_RESOLVED]: 'Xử lý cảnh báo',
  [ActivityType.CONFIG_CHANGE]: 'Thay đổi cấu hình',
  [ActivityType.DATA_SYNC]: 'Đồng bộ dữ liệu',
  [ActivityType.BACKUP]: 'Sao lưu',
};

const TYPE_COLORS = {
  [ActivityType.LOGIN]: '#89b4fa',
  [ActivityType.LOGOUT]: '#6c7086',
  [ActivityType.SYSTEM_UPDATE]: '#a6e3a1',
  [ActivityType.ALERT_CREATED]: '#f38ba8',
  [ActivityType.ALERT_RESOLVED]: '#a6e3a1',
  [ActivityType.CONFIG_CHANGE]: '#f9e2af',
  [ActivityType.DATA_SYNC]: '#94e2d5',
  [ActivityType.BACKUP]: '#cba6f7',
};

const ActivityCard = ({activity}) => {
  const {id, timestamp, type, user, system_code, system_name, message} = activity;
  const color = TYPE_COLORS[type] || colors.textMuted;
  const typeLabel = TYPE_LABELS[type] || type;

  const formatTime = ts => {
    const date = new Date(ts);
    return date.toLocaleString('vi-VN', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <View style={styles.card} testID={`activity-card-${id}`}>
      <View style={styles.header}>
        <View style={[styles.typeDot, {backgroundColor: color}]} />
        <Text style={[styles.type, {color}]}>{typeLabel}</Text>
        <View style={styles.flex1} />
        <Text style={styles.time}>{formatTime(timestamp)}</Text>
      </View>

      <Text style={styles.message}>{message}</Text>

      <View style={styles.footer}>
        <Text style={styles.user}>👤 {user}</Text>
        <Text style={styles.system}>
          {system_code} · {system_name}
        </Text>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  card: {
    backgroundColor: colors.surface,
    borderRadius: 12,
    padding: 14,
    marginBottom: 10,
    borderWidth: 1,
    borderColor: colors.border,
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 8,
  },
  typeDot: {
    width: 8,
    height: 8,
    borderRadius: 4,
    marginRight: 6,
  },
  type: {
    fontSize: 13,
    fontWeight: '600',
  },
  flex1: {
    flex: 1,
  },
  time: {
    fontSize: 12,
    color: colors.textMuted,
  },
  message: {
    fontSize: 14,
    color: colors.text,
    marginBottom: 10,
  },
  footer: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    borderTopWidth: 1,
    borderTopColor: colors.border,
    paddingTop: 8,
  },
  user: {
    fontSize: 12,
    color: colors.textSecondary,
  },
  system: {
    fontSize: 12,
    color: colors.textMuted,
  },
});

export default ActivityCard;
