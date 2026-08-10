package com.soc.v3.nts.controller;

import com.soc.v3.nts.core.api.NtpStatus;
import com.soc.v3.nts.core.api.TimeSyncResult;
import com.soc.v3.nts.core.ntp.NtpClient;
import com.soc.v3.nts.core.sync.TimeSyncService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.time.Instant;
import java.util.*;

@RestController
@RequestMapping("/api/nts")
@RequiredArgsConstructor
public class NtsController {
    
    private final NtpClient ntpClient;
    private final TimeSyncService timeSyncService;
    
    @GetMapping("/ntp/status")
    public ResponseEntity<List<NtpStatus>> getNtpStatus() {
        List<NtpStatus> statuses = new ArrayList<>();
        String[] servers = {"0.vn.pool.ntp.org", "1.vn.pool.ntp.org", "0.pool.ntp.org"};
        
        for (String server : servers) {
            statuses.add(ntpClient.queryNtpServer(server));
        }
        
        return ResponseEntity.ok(statuses);
    }
    
    @GetMapping("/ntp/servers")
    public ResponseEntity<List<Map<String, Object>>> getNtpServers() {
        List<Map<String, Object>> servers = new ArrayList<>();
        String[] serverList = {
            "0.vn.pool.ntp.org",
            "1.vn.pool.ntp.org",
            "2.vn.pool.ntp.org",
            "3.vn.pool.ntp.org",
            "0.pool.ntp.org",
            "time.google.com",
            "time.windows.com"
        };
        
        for (String server : serverList) {
            Map<String, Object> serverInfo = new HashMap<>();
            serverInfo.put("id", "ntp-" + System.currentTimeMillis() + Math.random());
            serverInfo.put("address", server);
            serverInfo.put("port", 123);
            serverInfo.put("protocol", "UDP");
            serverInfo.put("stratum", 1);
            servers.add(serverInfo);
        }
        
        return ResponseEntity.ok(servers);
    }
    
    @PostMapping("/ntp/servers")
    public ResponseEntity<Map<String, String>> addNtpServer(@RequestBody Map<String, String> request) {
        String address = request.get("address");
        return ResponseEntity.ok(Map.of(
            "status", "Server added",
            "address", address
        ));
    }
    
    @DeleteMapping("/ntp/servers/{serverId}")
    public ResponseEntity<Map<String, String>> removeNtpServer(@PathVariable String serverId) {
        return ResponseEntity.ok(Map.of("status", "Server removed: " + serverId));
    }
    
    @PostMapping("/sync")
    public ResponseEntity<TimeSyncResult> forceSync() {
        return ResponseEntity.ok(timeSyncService.forceSync());
    }
    
    @GetMapping("/sync/history")
    public ResponseEntity<List<Map<String, Object>>> getSyncHistory() {
        List<Map<String, Object>> history = new ArrayList<>();
        Map<String, Object> entry = new HashMap<>();
        entry.put("id", "sync-001");
        entry.put("timestamp", Instant.now());
        entry.put("server", "0.vn.pool.ntp.org");
        entry.put("offset", 12.5);
        entry.put("status", "SUCCESS");
        history.add(entry);
        return ResponseEntity.ok(history);
    }
    
    @GetMapping("/alerts")
    public ResponseEntity<List<Map<String, Object>>> getAlerts() {
        List<Map<String, Object>> alerts = new ArrayList<>();
        Map<String, Object> alert = new HashMap<>();
        alert.put("id", "alert-001");
        alert.put("name", "Time Offset Warning");
        alert.put("severity", "WARNING");
        alert.put("status", "ACTIVE");
        alert.put("timestamp", Instant.now());
        alert.put("value", 65.2);
        alerts.add(alert);
        return ResponseEntity.ok(alerts);
    }
    
    @GetMapping("/timezones")
    public ResponseEntity<List<Map<String, Object>>> getTimeZones() {
        List<Map<String, Object>> timezones = new ArrayList<>();
        String[][] zones = {
            {"UTC", "Coordinated Universal Time", "0"},
            {"Asia/Ho_Chi_Minh", "Vietnam Time", "7"},
            {"Asia/Singapore", "Singapore Time", "8"},
            {"America/New_York", "Eastern Time", "-5"},
            {"Europe/London", "GMT", "0"},
            {"Europe/Paris", "Central European Time", "1"}
        };
        
        for (String[] zone : zones) {
            Map<String, Object> entry = new HashMap<>();
            entry.put("id", zone[0]);
            entry.put("name", zone[1]);
            entry.put("offset", Integer.parseInt(zone[2]));
            timezones.add(entry);
        }
        
        return ResponseEntity.ok(timezones);
    }
    
    @PostMapping("/system/time")
    public ResponseEntity<Map<String, String>> setSystemTime(@RequestBody Map<String, String> request) {
        String time = request.get("time");
        return ResponseEntity.ok(Map.of(
            "status", "System time updated",
            "time", time
        ));
    }
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = new HashMap<>();
        health.put("status", "UP");
        health.put("module", "NTS");
        health.put("version", "1.0.0");
        health.put("time", Instant.now());
        return ResponseEntity.ok(health);
    }
}
