package com.soc.v3.cache.core.api;

import lombok.Builder;
import lombok.Data;

@Data
@Builder
public class CacheConfig {
    private String name;
    private String type;  // LOCAL, DISTRIBUTED, PERSISTENT, HYBRID
    private long ttl;  // Time To Live in seconds
    private long maxSize;
    private String evictionPolicy;  // LRU, LFU, FIFO, TTL
    private boolean enabled;
    private boolean statisticsEnabled;
    private String serializationFormat;
    private boolean compressionEnabled;
    private boolean encryptionEnabled;
}
