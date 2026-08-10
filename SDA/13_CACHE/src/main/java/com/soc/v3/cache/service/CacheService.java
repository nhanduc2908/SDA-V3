package com.soc.v3.cache.service;

import com.soc.v3.cache.core.api.Cache;
import com.soc.v3.cache.core.manager.CacheManager;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.Optional;

@Service
@RequiredArgsConstructor
@Slf4j
public class CacheService {
    
    private final CacheManager cacheManager;
    
    public <K, V> void put(String region, K key, V value) {
        Cache<K, V> cache = cacheManager.getCache(region);
        if (cache != null) {
            cache.put(key, value);
            log.debug("Cache put: region={}, key={}", region, key);
        } else {
            log.warn("Cache region not found: {}", region);
        }
    }
    
    public <K, V> Optional<V> get(String region, K key) {
        Cache<K, V> cache = cacheManager.getCache(region);
        if (cache != null) {
            return cache.get(key);
        }
        log.warn("Cache region not found: {}", region);
        return Optional.empty();
    }
    
    public <K> void remove(String region, K key) {
        Cache cache = cacheManager.getCache(region);
        if (cache != null) {
            cache.remove(key);
            log.debug("Cache remove: region={}, key={}", region, key);
        }
    }
    
    public void clear(String region) {
        Cache cache = cacheManager.getCache(region);
        if (cache != null) {
            cache.clear();
            log.info("Cache cleared: {}", region);
        }
    }
}
