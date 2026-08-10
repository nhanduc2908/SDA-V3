package com.soc.v3.mon.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;
import java.util.Map;

@Data
@Builder
public class Alert {
    private String id;
    private String name;
    private String description;
    private String severity;  // INFO, WARNING, CRITICAL
    private String status;    // ACTIVE, RESOLVED, ACKNOWLEDGED
    private String condition;
    private String source;
    private Map<String, Object> context;
    private Instant triggeredAt;
    private Instant resolvedAt;
    private String assignedTo;
    private String[] notificationChannels;
}
