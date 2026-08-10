package com.soc.v3.brs.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class RestoreJob {
    private String id;
    private String backupId;
    private String name;
    private String status;  // PENDING, RUNNING, COMPLETED, FAILED
    private Instant startTime;
    private Instant endTime;
    private long duration;
    private String targetLocation;
    private boolean validation;
    private boolean pointInTime;
    private int successCount;
    private int failureCount;
    private String errorMessage;
}
