package com.soc.v3.mon.core.alerts;

import com.soc.v3.mon.core.api.Alert;
import com.soc.v3.mon.core.api.Metric;
import lombok.extern.slf4j.Slf4j;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

@Component
@Slf4j
public class AlertEngine {
    
    private final Map<String, Alert> activeAlerts = new ConcurrentHashMap<>();
    private final NotificationService notificationService;
    
    public AlertEngine(NotificationService notificationService) {
        this.notificationService = notificationService;
    }
    
    @Scheduled(fixedDelay = 30000)
    public void checkAlerts() {
        log.debug("Checking alerts...");
        
        // Check CPU alert
        checkCpuAlert();
        
        // Check Memory alert
        checkMemoryAlert();
    }
    
    private void checkCpuAlert() {
        // This is simplified - in real implementation, would get from metrics storage
        // For demonstration, simulate alert
        double cpuUsage = Math.random() * 100;
        
        if (cpuUsage > 90) {
            Alert alert = Alert.builder()
                .id("alert-" + System.currentTimeMillis())
                .name("High CPU Usage")
                .description("CPU usage is critical: " + cpuUsage + "%")
                .severity("CRITICAL")
                .status("ACTIVE")
                .condition("cpu_usage > 90")
                .source("system")
                .triggeredAt(Instant.now())
                .notificationChannels(new String[]{"email", "slack"})
                .build();
            
            activeAlerts.put(alert.getId(), alert);
            notificationService.sendAlert(alert);
            log.warn("CPU Alert triggered: {}%", cpuUsage);
        } else if (cpuUsage > 70 && cpuUsage <= 90) {
            Alert alert = Alert.builder()
                .id("alert-" + System.currentTimeMillis())
                .name("High CPU Usage")
                .description("CPU usage is high: " + cpuUsage + "%")
                .severity("WARNING")
                .status("ACTIVE")
                .condition("cpu_usage > 70")
                .source("system")
                .triggeredAt(Instant.now())
                .notificationChannels(new String[]{"email"})
                .build();
            
            activeAlerts.put(alert.getId(), alert);
            notificationService.sendAlert(alert);
            log.warn("CPU Warning: {}%", cpuUsage);
        }
    }
    
    private void checkMemoryAlert() {
        // Simplified memory check
        double memoryUsage = Math.random() * 100;
        
        if (memoryUsage > 95) {
            Alert alert = Alert.builder()
                .id("alert-" + System.currentTimeMillis())
                .name("High Memory Usage")
                .description("Memory usage is critical: " + memoryUsage + "%")
                .severity("CRITICAL")
                .status("ACTIVE")
                .condition("memory_usage > 95")
                .source("system")
                .triggeredAt(Instant.now())
                .notificationChannels(new String[]{"email", "slack", "sms"})
                .build();
            
            activeAlerts.put(alert.getId(), alert);
            notificationService.sendAlert(alert);
            log.warn("Memory Alert triggered: {}%", memoryUsage);
        }
    }
    
    public List<Alert> getActiveAlerts() {
        return new ArrayList<>(activeAlerts.values());
    }
    
    public void resolveAlert(String alertId) {
        Alert alert = activeAlerts.remove(alertId);
        if (alert != null) {
            log.info("Alert resolved: {}", alertId);
        }
    }
}
