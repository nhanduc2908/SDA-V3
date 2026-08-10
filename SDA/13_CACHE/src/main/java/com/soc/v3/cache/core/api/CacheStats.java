package com.soc.v3.cache.core.api;

import lombok.Data;

@Data
public class CacheStats {
    private long requestCount;
    private long hitCount;
    private long missCount;
    private double hitRate;
    private double missRate;
    private long evictionCount;
    private long size;
    private long maxSize;
    private double loadFactor;
    private long averageLoadPenalty;
    private long totalLoadTime;
    private long totalLoadCount;
}
