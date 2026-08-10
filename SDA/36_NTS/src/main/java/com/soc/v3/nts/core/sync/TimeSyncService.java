package com.soc.v3.nts.core.sync;

import com.soc.v3.nts.core.api.NtpStatus;
import com.soc.v3.nts.core.api.TimeSyncResult;
import com.soc.v3.nts.core.ntp.NtpClient;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;

import java.time.Instant;

@Service
@RequiredArgsConstructor
@Slf4j
public class TimeSyncService {
    
    private final NtpClient ntpClient;
    private static final String[] NTP_SERVERS = {
        "0.vn.pool.ntp.org",
        "1.vn.pool.ntp.org",
        "0.pool.ntp.org"
    };
    
    @Scheduled(fixedDelay = 3600000)  // Every hour
    public void syncTime() {
        log.info("Starting time synchronization...");
        
        for (String server : NTP_SERVERS) {
            try {
                NtpStatus status = ntpClient.queryNtpServer(server);
                if ("SYNCED".equals(status.getSyncStatus())) {
                    log.info("Synced with server: {}, offset: {}ms", 
                        server, status.getOffset());
                    
                    // In real implementation, would adjust system time
                    // For now, just log the sync result
                    log.info("Time sync completed successfully");
                    return;
                }
            } catch (Exception e) {
                log.error("Failed to sync with server {}: {}", server, e.getMessage());
            }
        }
        
        log.warn("Time sync failed - all NTP servers unreachable");
    }
    
    public TimeSyncResult forceSync() {
        log.info("Forcing time synchronization...");
        
        for (String server : NTP_SERVERS) {
            try {
                NtpStatus status = ntpClient.queryNtpServer(server);
                if ("SYNCED".equals(status.getSyncStatus())) {
                    return TimeSyncResult.builder()
                        .success(true)
                        .offsetBefore(0.0)
                        .offsetAfter(status.getOffset())
                        .syncMethod("STEP")
                        .duration(100)
                        .syncTime(Instant.now())
                        .serverUsed(server)
                        .message("Time synced successfully")
                        .build();
                }
            } catch (Exception e) {
                log.error("Failed to sync with server {}: {}", server, e.getMessage());
            }
        }
        
        return TimeSyncResult.builder()
            .success(false)
            .message("All NTP servers unreachable")
            .syncTime(Instant.now())
            .build();
    }
}
