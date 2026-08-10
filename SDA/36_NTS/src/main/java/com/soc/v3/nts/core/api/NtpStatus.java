package com.soc.v3.nts.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class NtpStatus {
    private String serverId;
    private String serverAddress;
    private int stratum;
    private double offset;
    private double jitter;
    private double delay;
    private double dispersion;
    private double rootDelay;
    private double rootDispersion;
    private String syncStatus;  // SYNCED, UNSYNC, UNKNOWN
    private int pollInterval;
    private Instant lastSyncTime;
    private long syncAttempts;
}
