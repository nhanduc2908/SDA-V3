package com.soc.v3.brs.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class BackupJob {
    private String id;
    private String policyId;
    private String name;
    private String type;  // FULL, INCREMENTAL, DIFFERENTIAL
    private String status;  // PENDING, RUNNING, COMPLETED, FAILED
    private Instant startTime;
    private Instant endTime;
    private long size;
    private long duration;
    private String storageLocation;
    private String compressionType;
    private boolean encrypted;
    private int successCount;
    private int failureCount;
    private String errorMessage;
}
