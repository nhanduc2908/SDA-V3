package com.soc.v3.mon.core.metrics;

import com.soc.v3.mon.core.api.Metric;
import lombok.extern.slf4j.Slf4j;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import java.lang.management.ManagementFactory;
import java.lang.management.MemoryMXBean;
import java.lang.management.OperatingSystemMXBean;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;

@Component
@Slf4j
public class MetricCollector {
    
    private final MetricStorage metricStorage;
    
    public MetricCollector(MetricStorage metricStorage) {
        this.metricStorage = metricStorage;
    }
    
    @Scheduled(fixedDelay = 10000)
    public void collectSystemMetrics() {
        log.debug("Collecting system metrics...");
        
        List<Metric> metrics = new ArrayList<>();
        
        // CPU Metrics
        OperatingSystemMXBean osBean = ManagementFactory.getOperatingSystemMXBean();
        double cpuLoad = osBean.getSystemLoadAverage();
        metrics.add(Metric.builder()
            .name("system.cpu.usage")
            .type("GAUGE")
            .value(cpuLoad)
            .timestamp(Instant.now())
            .source("system")
            .unit("percent")
            .build());
        
        // Memory Metrics
        MemoryMXBean memoryBean = ManagementFactory.getMemoryMXBean();
        double heapUsed = memoryBean.getHeapMemoryUsage().getUsed();
        double heapMax = memoryBean.getHeapMemoryUsage().getMax();
        double memoryUsage = (heapUsed / heapMax) * 100;
        
        metrics.add(Metric.builder()
            .name("system.memory.usage")
            .type("GAUGE")
            .value(memoryUsage)
            .timestamp(Instant.now())
            .source("system")
            .unit("percent")
            .build());
        
        metrics.add(Metric.builder()
            .name("system.memory.used")
            .type("GAUGE")
            .value(heapUsed)
            .timestamp(Instant.now())
            .source("system")
            .unit("bytes")
            .build());
        
        // Store metrics
        metricStorage.storeMetrics(metrics);
        log.debug("Collected {} system metrics", metrics.size());
    }
}
