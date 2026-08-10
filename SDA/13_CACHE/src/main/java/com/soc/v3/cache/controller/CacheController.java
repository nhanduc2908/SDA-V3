package com.soc.v3.cache.controller;

import com.soc.v3.cache.core.api.Cache;
import com.soc.v3.cache.core.api.CacheStats;
import com.soc.v3.cache.core.manager.CacheManager;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.util.Map;

@RestController
@RequestMapping("/api/cache")
@RequiredArgsConstructor
public class CacheController {
    
    private final CacheManager cacheManager;
    
    @GetMapping("/stats")
    public ResponseEntity<Map<String, CacheStats>> getStats() {
        Map<String, CacheStats> stats = new java.util.HashMap<>();
        cacheManager.getAllCaches().forEach((name, cache) -> {
            stats.put(name, cache.getStats());
        });
        return ResponseEntity.ok(stats);
    }
    
    @DeleteMapping("/clear")
    public ResponseEntity<Map<String, String>> clearAll() {
        cacheManager.clearAllCaches();
        return ResponseEntity.ok(Map.of("status", "All caches cleared"));
    }
    
    @DeleteMapping("/regions/{region}/clear")
    public ResponseEntity<Map<String, String>> clearRegion(@PathVariable String region) {
        Cache cache = cacheManager.getCache(region);
        if (cache != null) {
            cache.clear();
            return ResponseEntity.ok(Map.of("status", "Cache region cleared: " + region));
        }
        return ResponseEntity.notFound().build();
    }
    
    @GetMapping("/regions/{region}/entries")
    public ResponseEntity<Map<Object, Object>> getEntries(@PathVariable String region) {
        Cache cache = cacheManager.getCache(region);
        if (cache != null) {
            // This is a simplified version
            return ResponseEntity.ok(new java.util.HashMap<>());
        }
        return ResponseEntity.notFound().build();
    }
    
    @DeleteMapping("/regions/{region}/entries/{key}")
    public ResponseEntity<Map<String, String>> removeEntry(
            @PathVariable String region,
            @PathVariable String key) {
        Cache cache = cacheManager.getCache(region);
        if (cache != null) {
            cache.remove(key);
            return ResponseEntity.ok(Map.of("status", "Entry removed"));
        }
        return ResponseEntity.notFound().build();
    }
    
    @PostMapping("/warm")
    public ResponseEntity<Map<String, String>> warmCache() {
        cacheManager.getAllCaches().forEach((name, cache) -> {
            cache.warm();
        });
        return ResponseEntity.ok(Map.of("status", "Cache warming started"));
    }
    
    @PostMapping("/backup")
    public ResponseEntity<Map<String, String>> backupCache() {
        cacheManager.getAllCaches().forEach((name, cache) -> {
            cache.backup();
        });
        return ResponseEntity.ok(Map.of("status", "Cache backup started"));
    }
    
    @PostMapping("/restore")
    public ResponseEntity<Map<String, String>> restoreCache() {
        cacheManager.getAllCaches().forEach((name, cache) -> {
            cache.restore();
        });
        return ResponseEntity.ok(Map.of("status", "Cache restore started"));
    }
    
    @GetMapping("/config")
    public ResponseEntity<Map<String, Object>> getConfig() {
        Map<String, Object> config = new java.util.HashMap<>();
        cacheManager.getAllCaches().forEach((name, cache) -> {
            config.put(name, cache.getConfig());
        });
        return ResponseEntity.ok(config);
    }
}
