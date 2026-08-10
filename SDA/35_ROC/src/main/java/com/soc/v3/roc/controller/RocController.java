package com.soc.v3.roc.controller;

import com.soc.v3.roc.core.api.RemoteServer;
import com.soc.v3.roc.core.api.RemoteSession;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.time.Instant;
import java.util.*;

@RestController
@RequestMapping("/api/roc")
public class RocController {
    
    @GetMapping("/servers")
    public ResponseEntity<List<RemoteServer>> getServers() {
        List<RemoteServer> servers = Arrays.asList(
            RemoteServer.builder()
                .id("srv-001")
                .name("Production Server")
                .hostname("prod-server.soc.com")
                .ipAddress("10.0.10.10")
                .protocol("SSH")
                .port(22)
                .username("admin")
                .status("ACTIVE")
                .location("DataCenter-1")
                .tags(new String[]{"production", "critical"})
                .build(),
            RemoteServer.builder()
                .id("srv-002")
                .name("Development Server")
                .hostname("dev-server.soc.com")
                .ipAddress("10.0.20.20")
                .protocol("SSH")
                .port(22)
                .username("dev")
                .status("ACTIVE")
                .location("DataCenter-1")
                .tags(new String[]{"development"})
                .build()
        );
        return ResponseEntity.ok(servers);
    }
    
    @GetMapping("/sessions")
    public ResponseEntity<List<RemoteSession>> getSessions() {
        List<RemoteSession> sessions = Arrays.asList(
            RemoteSession.builder()
                .id("sess-001")
                .serverId("srv-001")
                .userId("admin")
                .protocol("SSH")
                .status("ACTIVE")
                .startTime(Instant.now().minusSeconds(3600))
                .lastActivity(Instant.now().minusSeconds(60))
                .recording(true)
                .build()
        );
        return ResponseEntity.ok(sessions);
    }
    
    @PostMapping("/sessions/ssh/{serverId}")
    public ResponseEntity<Map<String, String>> connectSsh(@PathVariable String serverId) {
        return ResponseEntity.ok(Map.of(
            "status", "Connected",
            "sessionId", "sess-" + System.currentTimeMillis()
        ));
    }
    
    @PostMapping("/sessions/rdp/{serverId}")
    public ResponseEntity<Map<String, String>> connectRdp(@PathVariable String serverId) {
        return ResponseEntity.ok(Map.of(
            "status", "Connected",
            "sessionId", "sess-" + System.currentTimeMillis()
        ));
    }
    
    @DeleteMapping("/sessions/{sessionId}")
    public ResponseEntity<Map<String, String>> terminateSession(@PathVariable String sessionId) {
        return ResponseEntity.ok(Map.of("status", "Session terminated: " + sessionId));
    }
    
    @PostMapping("/upload/{serverId}")
    public ResponseEntity<Map<String, String>> uploadFile(@PathVariable String serverId) {
        return ResponseEntity.ok(Map.of("status", "File uploaded to: " + serverId));
    }
    
    @GetMapping("/download/{serverId}")
    public ResponseEntity<Map<String, String>> downloadFile(
            @PathVariable String serverId,
            @RequestParam String path) {
        return ResponseEntity.ok(Map.of(
            "status", "File downloaded",
            "path", path
        ));
    }
    
    @PostMapping("/execute/{serverId}/{scriptId}")
    public ResponseEntity<Map<String, Object>> executeScript(
            @PathVariable String serverId,
            @PathVariable String scriptId) {
        Map<String, Object> result = new HashMap<>();
        result.put("status", "SUCCESS");
        result.put("serverId", serverId);
        result.put("scriptId", scriptId);
        result.put("output", "Script executed successfully");
        return ResponseEntity.ok(result);
    }
    
    @GetMapping("/audit")
    public ResponseEntity<List<Map<String, Object>>> getAuditLog() {
        List<Map<String, Object>> logs = new ArrayList<>();
        Map<String, Object> log = new HashMap<>();
        log.put("id", "audit-001");
        log.put("action", "SSH_CONNECT");
        log.put("user", "admin");
        log.put("server", "prod-server.soc.com");
        log.put("timestamp", Instant.now());
        logs.add(log);
        return ResponseEntity.ok(logs);
    }
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = new HashMap<>();
        health.put("status", "UP");
        health.put("module", "ROC");
        health.put("version", "1.0.0");
        health.put("activeSessions", 1);
        return ResponseEntity.ok(health);
    }
}
