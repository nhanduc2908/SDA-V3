package com.soc.v3.admin.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class AuditLog {
    private String id;
    private String action;
    private String resource;
    private String userId;
    private String username;
    private String ipAddress;
    private String userAgent;
    private String details;
    private String status;  // SUCCESS, FAILURE
    private Instant timestamp;
}
