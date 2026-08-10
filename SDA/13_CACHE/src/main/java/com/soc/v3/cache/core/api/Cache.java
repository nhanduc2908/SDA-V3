package com.soc.v3.cache.core.api;

import java.util.Optional;
import java.util.Map;

public interface Cache<K, V> {
    
    // Basic Operations
    void put(K key, V value);
    void put(K key, V value, long ttl);
    Optional<V> get(K key);
    V getOrDefault(K key, V defaultValue);
    boolean containsKey(K key);
    void remove(K key);
    void clear();
    
    // Batch Operations
    void putAll(Map<? extends K, ? extends V> map);
    Map<K, V> getAll(Iterable<? extends K> keys);
    
    // Statistics
    long size();
    boolean isEmpty();
    CacheStats getStats();
    
    // Management
    void evict();
    void warm();
    void backup();
    void restore();
    
    // Configuration
    String getName();
    CacheConfig getConfig();
    void setConfig(CacheConfig config);
}
