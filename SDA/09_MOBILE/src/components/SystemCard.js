/**
 * SystemCard — Hiển thị thông tin một hệ thống SDA.
 */

import React from 'react';
import {Text, View, StyleSheet, TouchableOpacity} from 'react-native';

import {colors} from '../theme/colors';
import StatusBadge from './StatusBadge';

const SystemCard = ({system, onPress}) => {
  const {code, system: sysCode, name, group, description, status, uptime, cpu, memory} = system;

  return (
    <TouchableOpacity
      style={styles.card}
      onPress={onPress}
      activeOpacity={0.7}
      testID={`system-card-${code}`}>
      <View style={styles.header}>
        <View style={styles.codeContainer}>
          <Text style={styles.code}>{code}</Text>
        </View>
        <View style={styles.infoContainer}>
          <Text style={styles.name}>{sysCode}</Text>
          <Text style={styles.group}>{group}</Text>
        </View>
        <StatusBadge status={status} size="small" />
      </View>

      <Text style={styles.description} numberOfLines={2}>
        {description}
      </Text>

      <View style={styles.metrics}>
        <View style={styles.metric}>
          <Text style={styles.metricLabel}>Uptime</Text>
          <Text style={styles.metricValue}>{uptime}%</Text>
        </View>
        <View style={styles.metric}>
          <Text style={styles.metricLabel}>CPU</Text>
          <Text style={styles.metricValue}>{cpu}%</Text>
        </View>
        <View style={styles.metric}>
          <Text style={styles.metricLabel}>RAM</Text>
          <Text style={styles.metricValue}>{memory}%</Text>
        </View>
      </View>
    </TouchableOpacity>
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
  codeContainer: {
    width: 36,
    height: 36,
    borderRadius: 8,
    backgroundColor: colors.surfaceLight,
    alignItems: 'center',
    justifyContent: 'center',
    marginRight: 10,
  },
  code: {
    fontSize: 14,
    fontWeight: '700',
    color: colors.primary,
  },
  infoContainer: {
    flex: 1,
  },
  name: {
    fontSize: 16,
    fontWeight: '600',
    color: colors.text,
  },
  group: {
    fontSize: 12,
    color: colors.textMuted,
    marginTop: 2,
  },
  description: {
    fontSize: 13,
    color: colors.textSecondary,
    marginBottom: 10,
  },
  metrics: {
    flexDirection: 'row',
    borderTopWidth: 1,
    borderTopColor: colors.border,
    paddingTop: 10,
  },
  metric: {
    flex: 1,
    alignItems: 'center',
  },
  metricLabel: {
    fontSize: 11,
    color: colors.textMuted,
  },
  metricValue: {
    fontSize: 14,
    fontWeight: '600',
    color: colors.text,
    marginTop: 2,
  },
});

export default SystemCard;
