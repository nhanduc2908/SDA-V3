package com.soc.v3.mon.controller;

import com.soc.v3.mon.core.api.Metric;
import com.soc.v3.mon.core.api.Alert;
import com.soc.v3.mon.core.metrics.MetricStorage;
import com.soc.v3.mon.core.alerts.AlertEngine;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/mon")
@RequiredArgsConstructor
public class MonitoringController {
    
    private final MetricStorage metricStorage;
    private final AlertEngine alertEngine;
    
    @GetMapping("/metrics")
    public ResponseEntity<List<Metric>> getMetrics() {
        return ResponseEntity.ok(metricStorage.getRecentMetrics(100));
    }
    
    @GetMapping("/metrics/recent")
    public ResponseEntity<List<Metric>> getRecentMetrics(@RequestParam(defaultValue = "100") int count) {
        return ResponseEntity.ok(metricStorage.getRecentMetrics(count));
    }
    
    @DeleteMapping("/metrics/clear")
    public ResponseEntity<Map<String, String>> clearMetrics(
            @RequestParam(defaultValue = "30") int days) {
        metricStorage.clearMetrics();
        return ResponseEntity.ok(Map.of("status", "Metrics cleared"));
    }
    
    @GetMapping("/alerts")
    public ResponseEntity<List<Alert>> getAlerts() {
        return ResponseEntity.ok(alertEngine.getActiveAlerts());
    }
    
    @PostMapping("/alerts/rules")
    public ResponseEntity<Map<String, String>> createAlertRule(@RequestBody Map<String, Object> rule) {
        // Implementation would create alert rule
        return ResponseEntity.ok(Map.of("status", "Alert rule created"));
    }
    
    @PostMapping("/alerts/test")
    public ResponseEntity<Map<String, String>> testAlert() {
        Alert testAlert = Alert.builder()
            .id("test-" + System.currentTimeMillis())
            .name("Test Alert")
            .description("This is a test alert")
            .severity("INFO")
            .status("ACTIVE")
            .condition("test")
            .source("system")
            .notificationChannels(new String[]{"email"})
            .build();
        
        // Would send test notification
        return ResponseEntity.ok(Map.of("status", "Test alert sent"));
    }
    
    @PostMapping("/alerts/resolve/{alertId}")
    public ResponseEntity<Map<String, String>> resolveAlert(@PathVariable String alertId) {
        alertEngine.resolveAlert(alertId);
        return ResponseEntity.ok(Map.of("status", "Alert resolved"));
    }
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = Map.of(
            "status", "UP",
            "module", "MON",
            "version", "1.0.0",
            "metricsCount", metricStorage.getMetricCount(),
            "activeAlerts", alertEngine.getActiveAlerts().size()
        );
        return ResponseEntity.ok(health);
    }
}
