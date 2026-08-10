/**
 * StatusBadge — Hiển thị trạng thái hệ thống dưới dạng badge.
 */

import React from 'react';
import {Text, View, StyleSheet} from 'react-native';

import {STATUS_COLORS, SystemStatus} from '../constants';
import {colors} from '../theme/colors';

const STATUS_LABELS = {
  [SystemStatus.RUNNING]: 'Đang chạy',
  [SystemStatus.STOPPED]: 'Đã dừng',
  [SystemStatus.DEGRADED]: 'Suy giảm',
  [SystemStatus.MAINTENANCE]: 'Bảo trì',
  [SystemStatus.UNKNOWN]: 'Không rõ',
};

const StatusBadge = ({status, size = 'normal'}) => {
  const color = STATUS_COLORS[status] || colors.textMuted;
  const label = STATUS_LABELS[status] || status;

  const isSmall = size === 'small';

  return (
    <View
      style={[
        styles.badge,
        {backgroundColor: color},
        isSmall && styles.badgeSmall,
      ]}>
      <Text style={[styles.text, isSmall && styles.textSmall]}>{label}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  badge: {
    paddingHorizontal: 10,
    paddingVertical: 4,
    borderRadius: 12,
    alignSelf: 'flex-start',
  },
  badgeSmall: {
    paddingHorizontal: 6,
    paddingVertical: 2,
    borderRadius: 8,
  },
  text: {
    fontSize: 12,
    fontWeight: '600',
    color: colors.white,
  },
  textSmall: {
    fontSize: 10,
  },
});

export default StatusBadge;
