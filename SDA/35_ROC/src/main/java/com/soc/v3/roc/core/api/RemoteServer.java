package com.soc.v3.roc.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;

@Data
@Builder
public class RemoteServer {
    private String id;
    private String name;
    private String hostname;
    private String ipAddress;
    private String protocol;  // SSH, RDP, VNC
    private int port;
    private String username;
    private String authenticationType;  // PASSWORD, KEY
    private String status;  // ACTIVE, MAINTENANCE, OFFLINE
    private String location;
    private String[] tags;
    private Instant lastConnected;
}
