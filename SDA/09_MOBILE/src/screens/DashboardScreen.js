/**
 * DashboardScreen — Màn hình tổng quan cho Mobile Application SDA.
 */

import React, {useEffect, useState, useCallback} from 'react';
import {
  Text,
  View,
  ScrollView,
  StyleSheet,
  RefreshControl,
  ActivityIndicator,
} from 'react-native';

import {apiClient} from '../services/api';
import {colors} from '../theme/colors';
import KpiCard from '../components/KpiCard';
import StatusBadge from '../components/StatusBadge';
import {SystemStatus} from '../constants';

const DashboardScreen = ({user}) => {
  const [overview, setOverview] = useState(null);
  const [systems, setSystems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadData = useCallback(async () => {
    try {
      const [overviewData, systemsData] = await Promise.all([
        apiClient.getOverview(),
        apiClient.getSystems(),
      ]);
      setOverview(overviewData);
      setSystems(systemsData);
    } catch (error) {
      console.error('Failed to load dashboard data:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const onRefresh = useCallback(() => {
    setRefreshing(true);
    loadData();
  }, [loadData]);

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={colors.primary} />
        <Text style={styles.loadingText}>Đang tải dữ liệu...</Text>
      </View>
    );
  }

  const statusCounts = {
    [SystemStatus.RUNNING]: systems.filter(s => s.status === SystemStatus.RUNNING).length,
    [SystemStatus.DEGRADED]: systems.filter(s => s.status === SystemStatus.DEGRADED).length,
    [SystemStatus.STOPPED]: systems.filter(s => s.status === SystemStatus.STOPPED).length,
    [SystemStatus.MAINTENANCE]: systems.filter(s => s.status === SystemStatus.MAINTENANCE).length,
    [SystemStatus.UNKNOWN]: systems.filter(s => s.status === SystemStatus.UNKNOWN).length,
  };

  return (
    <ScrollView
      style={styles.container}
      contentContainerStyle={styles.content}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />
      }>
      {/* Header */}
      <View style={styles.header}>
        <Text style={styles.greeting}>Xin chào, {user?.full_name || 'Người dùng'}</Text>
        <Text style={styles.subtitle}>Tổng quan hệ thống SDA</Text>
      </View>

      {/* KPI Cards */}
      <View style={styles.kpiRow}>
        <KpiCard label="Tổng hệ thống" value={overview?.total_systems || 0} color={colors.primary} />
        <KpiCard label="Đang chạy" value={overview?.running_count || 0} color={colors.success} />
        <KpiCard label="Suy giảm" value={overview?.degraded_count || 0} color={colors.warning} />
      </View>
      <View style={styles.kpiRow}>
        <KpiCard label="Đã dừng" value={overview?.stopped_count || 0} color={colors.danger} />
        <KpiCard label="Bảo trì" value={overview?.maintenance_count || 0} color={colors.info} />
        <KpiCard label="Uptime TB" value={`${overview?.uptime_avg || 0}%`} color={colors.secondary} />
      </View>

      {/* Status Summary */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Trạng thái hệ thống</Text>
        <View style={styles.statusRow}>
          <View style={styles.statusItem}>
            <StatusBadge status={SystemStatus.RUNNING} size="small" />
            <Text style={styles.statusCount}>{statusCounts[SystemStatus.RUNNING]}</Text>
          </View>
          <View style={styles.statusItem}>
            <StatusBadge status={SystemStatus.DEGRADED} size="small" />
            <Text style={styles.statusCount}>{statusCounts[SystemStatus.DEGRADED]}</Text>
          </View>
          <View style={styles.statusItem}>
            <StatusBadge status={SystemStatus.STOPPED} size="small" />
            <Text style={styles.statusCount}>{statusCounts[SystemStatus.STOPPED]}</Text>
          </View>
          <View style={styles.statusItem}>
            <StatusBadge status={SystemStatus.MAINTENANCE} size="small" />
            <Text style={styles.statusCount}>{statusCounts[SystemStatus.MAINTENANCE]}</Text>
          </View>
        </View>
      </View>

      {/* Resource Usage */}
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Tài nguyên trung bình</Text>
        <View style={styles.resourceRow}>
          <View style={styles.resourceItem}>
            <Text style={styles.resourceLabel}>CPU</Text>
            <Text style={styles.resourceValue}>{overview?.cpu_avg || 0}%</Text>
          </View>
          <View style={styles.resourceItem}>
            <Text style={styles.resourceLabel}>RAM</Text>
            <Text style={styles.resourceValue}>{overview?.memory_avg || 0}%</Text>
          </View>
          <View style={styles.resourceItem}>
            <Text style={styles.resourceLabel}>Uptime</Text>
            <Text style={styles.resourceValue}>{overview?.uptime_avg || 0}%</Text>
          </View>
        </View>
      </View>

      {/* Demo mode indicator */}
      {apiClient.isDemoMode ? (
        <View style={styles.demoBadge}>
          <Text style={styles.demoText}>Chế độ demo (offline)</Text>
        </View>
      ) : null}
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
  loadingContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: colors.background,
  },
  loadingText: {
    marginTop: 12,
    fontSize: 14,
    color: colors.textSecondary,
  },
  header: {
    marginBottom: 16,
  },
  greeting: {
    fontSize: 20,
    fontWeight: '700',
    color: colors.text,
  },
  subtitle: {
    fontSize: 14,
    color: colors.textSecondary,
    marginTop: 4,
  },
  kpiRow: {
    flexDirection: 'row',
    marginBottom: 12,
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
  statusRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
  },
  statusItem: {
    alignItems: 'center',
  },
  statusCount: {
    fontSize: 18,
    fontWeight: '700',
    color: colors.text,
    marginTop: 4,
  },
  resourceRow: {
    flexDirection: 'row',
    justifyContent: 'space-around',
  },
  resourceItem: {
    alignItems: 'center',
  },
  resourceLabel: {
    fontSize: 12,
    color: colors.textMuted,
  },
  resourceValue: {
    fontSize: 20,
    fontWeight: '700',
    color: colors.primary,
    marginTop: 4,
  },
  demoBadge: {
    backgroundColor: 'rgba(249, 226, 175, 0.15)',
    borderRadius: 8,
    padding: 10,
    alignItems: 'center',
    marginTop: 4,
  },
  demoText: {
    fontSize: 12,
    color: colors.warning,
    fontWeight: '600',
  },
});

export default DashboardScreen;
