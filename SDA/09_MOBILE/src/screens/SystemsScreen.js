/**
 * SystemsScreen — Màn hình quản lý 44 hệ thống SDA.
 */

import React, {useEffect, useState, useCallback} from 'react';
import {
  Text,
  View,
  FlatList,
  StyleSheet,
  TextInput,
  TouchableOpacity,
  ActivityIndicator,
  RefreshControl,
} from 'react-native';

import {apiClient} from '../services/api';
import {colors} from '../theme/colors';
import SystemCard from '../components/SystemCard';
import {SYSTEM_STATUS, SystemStatus} from '../constants';

const SystemsScreen = () => {
  const [systems, setSystems] = useState([]);
  const [filtered, setFiltered] = useState([]);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadData = useCallback(async () => {
    try {
      const data = await apiClient.getSystems();
      setSystems(data);
      setFiltered(data);
    } catch (error) {
      console.error('Failed to load systems:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useEffect(() => {
    loadData();
  }, [loadData]);

  // Lọc dữ liệu
  useEffect(() => {
    let result = systems;

    // Lọc theo trạng thái
    if (statusFilter) {
      result = result.filter(s => s.status === statusFilter);
    }

    // Lọc theo từ khóa
    if (search.trim()) {
      const keyword = search.trim().toLowerCase();
      result = result.filter(
        s =>
          s.system.toLowerCase().includes(keyword) ||
          s.name.toLowerCase().includes(keyword) ||
          s.group.toLowerCase().includes(keyword) ||
          s.code.includes(keyword),
      );
    }

    setFiltered(result);
  }, [systems, search, statusFilter]);

  const onRefresh = useCallback(() => {
    setRefreshing(true);
    loadData();
  }, [loadData]);

  const handleSystemPress = system => {
    // TODO: Mở chi tiết hệ thống
    console.log('System pressed:', system.code);
  };

  const renderFilterButton = (label, value) => {
    const isActive = statusFilter === value;
    return (
      <TouchableOpacity
        style={[styles.filterButton, isActive && styles.filterButtonActive]}
        onPress={() => setStatusFilter(isActive ? null : value)}>
        <Text style={[styles.filterText, isActive && styles.filterTextActive]}>{label}</Text>
      </TouchableOpacity>
    );
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={colors.primary} />
        <Text style={styles.loadingText}>Đang tải hệ thống...</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      {/* Search */}
      <View style={styles.searchContainer}>
        <TextInput
          style={styles.searchInput}
          placeholder="Tìm kiếm hệ thống..."
          placeholderTextColor={colors.textMuted}
          value={search}
          onChangeText={setSearch}
          testID="systems-search"
        />
      </View>

      {/* Status filters */}
      <View style={styles.filters}>
        {renderFilterButton('Tất cả', null)}
        {renderFilterButton('Đang chạy', SystemStatus.RUNNING)}
        {renderFilterButton('Suy giảm', SystemStatus.DEGRADED)}
        {renderFilterButton('Đã dừng', SystemStatus.STOPPED)}
        {renderFilterButton('Bảo trì', SystemStatus.MAINTENANCE)}
      </View>

      {/* List */}
      <FlatList
        data={filtered}
        keyExtractor={item => item.code}
        renderItem={({item}) => (
          <SystemCard system={item} onPress={() => handleSystemPress(item)} />
        )}
        contentContainerStyle={styles.listContent}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />
        }
        ListEmptyComponent={
          <View style={styles.emptyContainer}>
            <Text style={styles.emptyText}>Không tìm thấy hệ thống nào</Text>
          </View>
        }
        testID="systems-list"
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
  searchContainer: {
    padding: 12,
    paddingBottom: 4,
  },
  searchInput: {
    backgroundColor: colors.surface,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: colors.border,
    paddingVertical: 10,
    paddingHorizontal: 14,
    fontSize: 15,
    color: colors.text,
  },
  filters: {
    flexDirection: 'row',
    paddingHorizontal: 12,
    paddingBottom: 8,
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

export default SystemsScreen;
