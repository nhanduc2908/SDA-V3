/**
 * AlertCard — Hiển thị thông tin một cảnh báo.
 */

import React from 'react';
import {Text, View, StyleSheet} from 'react-native';

import {SEVERITY_COLORS, AlertSeverity} from '../constants';
import {colors} from '../theme/colors';

const SEVERITY_LABELS = {
  [AlertSeverity.CRITICAL]: 'Nghiêm trọng',
  [AlertSeverity.HIGH]: 'Cao',
  [AlertSeverity.MEDIUM]: 'Trung bình',
  [AlertSeverity.LOW]: 'Thấp',
  [AlertSeverity.INFO]: 'Thông tin',
};

const AlertCard = ({alert}) => {
  const {id, timestamp, severity, system_code, system_name, message, status} = alert;
  const color = SEVERITY_COLORS[severity] || colors.textMuted;
  const severityLabel = SEVERITY_LABELS[severity] || severity;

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
    <View style={styles.card} testID={`alert-card-${id}`}>
      <View style={styles.header}>
        <View style={[styles.severityDot, {backgroundColor: color}]} />
        <Text style={[styles.severity, {color}]}>{severityLabel}</Text>
        <View style={styles.flex1} />
        <Text style={styles.time}>{formatTime(timestamp)}</Text>
      </View>

      <Text style={styles.message}>{message}</Text>

      <View style={styles.footer}>
        <Text style={styles.system}>
          {system_code} · {system_name}
        </Text>
        <View
          style={[
            styles.statusBadge,
            status === 'active' ? styles.statusActive : styles.statusResolved,
          ]}>
          <Text
            style={[
              styles.statusText,
              status === 'active' ? styles.statusTextActive : styles.statusTextResolved,
            ]}>
            {status === 'active' ? 'Đang hoạt động' : 'Đã xử lý'}
          </Text>
        </View>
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
  severityDot: {
    width: 8,
    height: 8,
    borderRadius: 4,
    marginRight: 6,
  },
  severity: {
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
  system: {
    fontSize: 12,
    color: colors.textSecondary,
  },
  statusBadge: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 8,
  },
  statusActive: {
    backgroundColor: 'rgba(239, 68, 68, 0.15)',
  },
  statusResolved: {
    backgroundColor: 'rgba(34, 197, 94, 0.15)',
  },
  statusText: {
    fontSize: 11,
    fontWeight: '600',
  },
  statusTextActive: {
    color: '#ef4444',
  },
  statusTextResolved: {
    color: '#22c55e',
  },
});

export default AlertCard;
