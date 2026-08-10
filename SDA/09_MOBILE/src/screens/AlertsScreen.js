/**
 * AlertsScreen — Màn hình cảnh báo cho Mobile Application SDA.
 */

import React, {useEffect, useState, useCallback} from 'react';
import {
  Text,
  View,
  FlatList,
  StyleSheet,
  TouchableOpacity,
  ActivityIndicator,
  RefreshControl,
} from 'react-native';

import {apiClient} from '../services/api';
import {colors} from '../theme/colors';
import AlertCard from '../components/AlertCard';
import {ALERT_SEVERITIES, AlertSeverity} from '../constants';

const AlertsScreen = () => {
  const [alerts, setAlerts] = useState([]);
  const [severityFilter, setSeverityFilter] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadData = useCallback(async () => {
    try {
      const data = await apiClient.getAlerts(50, severityFilter);
      setAlerts(data);
    } catch (error) {
      console.error('Failed to load alerts:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, [severityFilter]);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const onRefresh = useCallback(() => {
    setRefreshing(true);
    loadData();
  }, [loadData]);

  const renderFilterButton = (label, value) => {
    const isActive = severityFilter === value;
    return (
      <TouchableOpacity
        style={[styles.filterButton, isActive && styles.filterButtonActive]}
        onPress={() => setSeverityFilter(isActive ? null : value)}>
        <Text style={[styles.filterText, isActive && styles.filterTextActive]}>{label}</Text>
      </TouchableOpacity>
    );
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={colors.primary} />
        <Text style={styles.loadingText}>Đang tải cảnh báo...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      {/* Severity filters */}
      <View style={styles.filters}>
        {renderFilterButton('Tất cả', null)}
        {renderFilterButton('Nghiêm trọng', AlertSeverity.CRITICAL)}
        {renderFilterButton('Cao', AlertSeverity.HIGH)}
        {renderFilterButton('Trung bình', AlertSeverity.MEDIUM)}
        {renderFilterButton('Thấp', AlertSeverity.LOW)}
      </View>

      {/* List */}
      <FlatList
        data={alerts}
        keyExtractor={item => String(item.id)}
        renderItem={({item}) => <AlertCard alert={item} />}
        contentContainerStyle={styles.listContent}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />
        }
        ListEmptyComponent={
          <View style={styles.emptyContainer}>
            <Text style={styles.emptyText}>Không có cảnh báo nào</Text>
          </View>
        }
        testID="alerts-list"
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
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
  filters: {
    flexDirection: 'row',
    paddingHorizontal: 12,
    paddingVertical: 8,
    flexWrap: 'wrap',
  },
  filterButton: {
    paddingHorizontal: 10,
    paddingVertical: 6,
    borderRadius: 16,
    backgroundColor: colors.surface,
    borderWidth: 1,
    borderColor: colors.border,
    marginRight: 6,
    marginBottom: 6,
  },
  filterButtonActive: {
    backgroundColor: colors.primary,
    borderColor: colors.primary,
  },
  filterText: {
    fontSize: 12,
    color: colors.textSecondary,
  },
  filterTextActive: {
    color: colors.textOnPrimary,
    fontWeight: '600',
  },
  listContent: {
    padding: 12,
    paddingBottom: 32,
  },
  emptyContainer: {
    padding: 32,
    alignItems: 'center',
  },
  emptyText: {
    fontSize: 14,
    color: colors.textMuted,
  },
});

export default AlertsScreen;
