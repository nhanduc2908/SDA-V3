package com.soc.v3.mon.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class Metric {
    private String name;
    private String type;  // GAUGE, COUNTER, HISTOGRAM, SUMMARY
    private double value;
    private Instant timestamp;
    private String source;
    private String[] tags;
    private String unit;
    private String description;
}
