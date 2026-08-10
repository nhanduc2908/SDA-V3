package com.soc.v3.nts.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class TimeSyncResult {
    private boolean success;
    private double offsetBefore;
    private double offsetAfter;
    private String syncMethod;  // STEP, SLEW
    private long duration;
    private Instant syncTime;
    private String serverUsed;
    private String message;
}
