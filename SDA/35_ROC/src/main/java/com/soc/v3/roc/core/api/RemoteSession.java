package com.soc.v3.roc.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class RemoteSession {
    private String id;
    private String serverId;
    private String userId;
    private String protocol;  // SSH, RDP, VNC
    private String status;  // ACTIVE, IDLE, TERMINATED
    private Instant startTime;
    private Instant lastActivity;
    private Instant endTime;
    private String clientIp;
    private boolean recording;
}
