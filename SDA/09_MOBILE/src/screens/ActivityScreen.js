/**
 * ActivityScreen — Màn hình hoạt động cho Mobile Application SDA.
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
import ActivityCard from '../components/ActivityCard';
import {ACTIVITY_TYPES, ActivityType} from '../constants';

const TYPE_LABELS = {
  [ActivityType.LOGIN]: 'Đăng nhập',
  [ActivityType.LOGOUT]: 'Đăng xuất',
  [ActivityType.SYSTEM_UPDATE]: 'Cập nhật',
  [ActivityType.ALERT_CREATED]: 'Cảnh báo',
  [ActivityType.ALERT_RESOLVED]: 'Xử lý',
  [ActivityType.CONFIG_CHANGE]: 'Cấu hình',
  [ActivityType.DATA_SYNC]: 'Đồng bộ',
  [ActivityType.BACKUP]: 'Sao lưu',
};

const ActivityScreen = () => {
  const [activities, setActivities] = useState([]);
  const [typeFilter, setTypeFilter] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadData = useCallback(async () => {
    try {
      const data = await apiClient.getActivity(100, typeFilter);
      setActivities(data);
    } catch (error) {
      console.error('Failed to load activities:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, [typeFilter]);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const onRefresh = useCallback(() => {
    setRefreshing(true);
    loadData();
  }, [loadData]);

  const renderFilterButton = (label, value) => {
    const isActive = typeFilter === value;
    return (
      <TouchableOpacity
        style={[styles.filterButton, isActive && styles.filterButtonActive]}
        onPress={() => setTypeFilter(isActive ? null : value)}>
        <Text style={[styles.filterText, isActive && styles.filterTextActive]}>{label}</Text>
      </TouchableOpacity>
    );
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={colors.primary} />
        <Text style={styles.loadingText}>Đang tải hoạt động...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      {/* Type filters */}
      <View style={styles.filters}>
        {renderFilterButton('Tất cả', null)}
        {ACTIVITY_TYPES.map(type => (
          <React.Fragment key={type}>
            {renderFilterButton(TYPE_LABELS[type] || type, type)}
          </React.Fragment>
        ))}
      </View>

      {/* List */}
      <FlatList
        data={activities}
        keyExtractor={item => String(item.id)}
        renderItem={({item}) => <ActivityCard activity={item} />}
        contentContainerStyle={styles.listContent}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />
        }
        ListEmptyComponent={
          <View style={styles.emptyContainer}>
            <Text style={styles.emptyText}>Không có hoạt động nào</Text>
          </View>
        }
        testID="activity-list"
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

export default ActivityScreen;
