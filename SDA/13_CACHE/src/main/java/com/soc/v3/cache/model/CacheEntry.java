package com.soc.v3.cache.model;

import lombok.Data;
import javax.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "cache_entries")
@Data
public class CacheEntry {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(name = "cache_region", nullable = false)
    private String cacheRegion;
    
    @Column(name = "cache_key", nullable = false, length = 500)
    private String cacheKey;
    
    @Column(name = "cache_value", columnDefinition = "LONGTEXT")
    private String cacheValue;
    
    @Column(name = "ttl")
    private Long ttl;
    
    @Column(name = "created_at")
    private LocalDateTime createdAt;
    
    @Column(name = "expires_at")
    private LocalDateTime expiresAt;
    
    @Column(name = "hit_count")
    private Long hitCount;
    
    @Column(name = "last_accessed")
    private LocalDateTime lastAccessed;
}
