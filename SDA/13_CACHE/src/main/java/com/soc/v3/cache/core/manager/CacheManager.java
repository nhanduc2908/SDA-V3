package com.soc.v3.cache.core.manager;

import com.soc.v3.cache.core.api.Cache;
import com.soc.v3.cache.core.api.CacheConfig;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;

import javax.annotation.PostConstruct;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.Optional;

@Component
@Slf4j
public class CacheManager {
    
    private final Map<String, Cache<Object, Object>> caches = new ConcurrentHashMap<>();
    private final Map<String, CacheConfig> cacheConfigs = new ConcurrentHashMap<>();
    
    @PostConstruct
    public void init() {
        log.info("CacheManager initialized");
        // Initialize default caches
        createDefaultCaches();
    }
    
    private void createDefaultCaches() {
        // Create default cache regions
        createCache("DEFAULT", CacheConfig.builder()
            .name("DEFAULT")
            .type("LOCAL")
            .ttl(3600)
            .maxSize(10000)
            .evictionPolicy("LRU")
            .enabled(true)
            .statisticsEnabled(true)
            .build());
        
        createCache("SESSION", CacheConfig.builder()
            .name("SESSION")
            .type("LOCAL")
            .ttl(1800)
            .maxSize(5000)
            .evictionPolicy("TTL")
            .enabled(true)
            .statisticsEnabled(true)
            .build());
        
        createCache("DATA", CacheConfig.builder()
            .name("DATA")
            .type("HYBRID")
            .ttl(86400)
            .maxSize(100000)
            .evictionPolicy("LRU")
            .enabled(true)
            .statisticsEnabled(true)
            .build());
        
        log.info("Default caches created: {}", caches.keySet());
    }
    
    public <K, V> Cache<K, V> getCache(String name) {
        return (Cache<K, V>) caches.get(name);
    }
    
    public <K, V> Cache<K, V> createCache(String name, CacheConfig config) {
        // Implementation will create appropriate cache based on type
        // This is a simplified version
        log.info("Creating cache: {} with config: {}", name, config);
        return (Cache<K, V>) caches.computeIfAbsent(name, k -> new LocalCache<>(config));
    }
    
    public void removeCache(String name) {
        Cache cache = caches.remove(name);
        if (cache != null) {
            cache.clear();
            log.info("Cache removed: {}", name);
        }
    }
    
    public void clearAllCaches() {
        caches.values().forEach(Cache::clear);
        log.info("All caches cleared");
    }
    
    public Map<String, Cache<Object, Object>> getAllCaches() {
        return caches;
    }
    
    public boolean cacheExists(String name) {
        return caches.containsKey(name);
    }
    
    // Inner class for Local Cache implementation
    private static class LocalCache<K, V> implements Cache<K, V> {
        private final CacheConfig config;
        private final Map<K, CacheEntry<V>> store;
        
        public LocalCache(CacheConfig config) {
            this.config = config;
            this.store = new ConcurrentHashMap<>();
        }
        
        @Override
        public void put(K key, V value) {
            store.put(key, new CacheEntry<>(value, System.currentTimeMillis()));
        }
        
        @Override
        public void put(K key, V value, long ttl) {
            store.put(key, new CacheEntry<>(value, System.currentTimeMillis(), ttl));
        }
        
        @Override
        public Optional<V> get(K key) {
            CacheEntry<V> entry = store.get(key);
            if (entry != null && !entry.isExpired()) {
                return Optional.of(entry.getValue());
            }
            store.remove(key);
            return Optional.empty();
        }
        
        @Override
        public V getOrDefault(K key, V defaultValue) {
            return get(key).orElse(defaultValue);
        }
        
        @Override
        public boolean containsKey(K key) {
            return store.containsKey(key);
        }
        
        @Override
        public void remove(K key) {
            store.remove(key);
        }
        
        @Override
        public void clear() {
            store.clear();
        }
        
        @Override
        public void putAll(Map<? extends K, ? extends V> map) {
            map.forEach(this::put);
        }
        
        @Override
        public Map<K, V> getAll(Iterable<? extends K> keys) {
            Map<K, V> result = new ConcurrentHashMap<>();
            for (K key : keys) {
                get(key).ifPresent(value -> result.put(key, value));
            }
            return result;
        }
        
        @Override
        public long size() {
            return store.size();
        }
        
        @Override
        public boolean isEmpty() {
            return store.isEmpty();
        }
        
        @Override
        public CacheStats getStats() {
            return new CacheStats();
        }
        
        @Override
        public void evict() {
            // Eviction logic
            store.clear();
        }
        
        @Override
        public void warm() {
            // Warming logic
        }
        
        @Override
        public void backup() {
            // Backup logic
        }
        
        @Override
        public void restore() {
            // Restore logic
        }
        
        @Override
        public String getName() {
            return config.getName();
        }
        
        @Override
        public CacheConfig getConfig() {
            return config;
        }
        
        @Override
        public void setConfig(CacheConfig config) {
            // Update config
        }
        
        // Inner class for cache entry
        private static class CacheEntry<V> {
            private final V value;
            private final long timestamp;
            private final long ttl;
            
            public CacheEntry(V value, long timestamp) {
                this(value, timestamp, -1);
            }
            
            public CacheEntry(V value, long timestamp, long ttl) {
                this.value = value;
                this.timestamp = timestamp;
                this.ttl = ttl;
            }
            
            public V getValue() {
                return value;
            }
            
            public boolean isExpired() {
                if (ttl <= 0) return false;
                return System.currentTimeMillis() - timestamp > ttl * 1000;
            }
        }
    }
}
