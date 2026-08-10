package com.soc.v3.nts.core.ntp;

import lombok.extern.slf4j.Slf4j;
import org.apache.commons.net.ntp.NTPUDPClient;
import org.apache.commons.net.ntp.TimeInfo;
import org.springframework.stereotype.Component;

import java.net.InetAddress;
import java.time.Instant;

@Component
@Slf4j
public class NtpClient {
    
    public NtpStatus queryNtpServer(String serverAddress) {
        try {
            NTPUDPClient client = new NTPUDPClient();
            client.setDefaultTimeout(5000);
            
            InetAddress address = InetAddress.getByName(serverAddress);
            TimeInfo timeInfo = client.getTime(address);
            timeInfo.computeDetails();
            
            return NtpStatus.builder()
                .serverAddress(serverAddress)
                .offset(timeInfo.getOffset() != null ? timeInfo.getOffset() : 0.0)
                .delay(timeInfo.getDelay() != null ? timeInfo.getDelay() : 0.0)
                .jitter(timeInfo.getJitter() != null ? timeInfo.getJitter() : 0.0)
                .syncStatus("SYNCED")
                .lastSyncTime(Instant.now())
                .build();
                
        } catch (Exception e) {
            log.error("Error querying NTP server {}: {}", serverAddress, e.getMessage());
            return NtpStatus.builder()
                .serverAddress(serverAddress)
                .syncStatus("UNSYNC")
                .lastSyncTime(Instant.now())
                .build();
        }
    }
}
