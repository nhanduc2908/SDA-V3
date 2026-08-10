package com.soc.v3.mon.core.metrics;

import com.soc.v3.mon.core.api.Metric;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.ArrayList;

@Component
@Slf4j
public class MetricStorage {
    
    private final ConcurrentLinkedQueue<Metric> metricQueue = new ConcurrentLinkedQueue<>();
    private static final int MAX_QUEUE_SIZE = 10000;
    
    public void storeMetrics(List<Metric> metrics) {
        for (Metric metric : metrics) {
            if (metricQueue.size() >= MAX_QUEUE_SIZE) {
                metricQueue.poll(); // Remove oldest
            }
            metricQueue.offer(metric);
        }
    }
    
    public List<Metric> getRecentMetrics(int count) {
        List<Metric> recent = new ArrayList<>();
        metricQueue.stream()
            .limit(Math.min(count, metricQueue.size()))
            .forEach(recent::add);
        return recent;
    }
    
    public void clearMetrics() {
        metricQueue.clear();
        log.info("Metrics cleared");
    }
    
    public int getMetricCount() {
        return metricQueue.size();
    }
}
