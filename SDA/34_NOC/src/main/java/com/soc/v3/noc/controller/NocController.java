package com.soc.v3.noc.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import java.util.*;

@RestController
@RequestMapping("/api/noc")
public class NocController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = new HashMap<>();
        health.put("status", "UP");
        health.put("module", "NOC");
        health.put("version", "1.0.0");
        return ResponseEntity.ok(health);
    }
    
    @GetMapping("/devices")
    public ResponseEntity<List<Map<String, Object>>> getDevices() {
        List<Map<String, Object>> devices = new ArrayList<>();
        Map<String, Object> device = new HashMap<>();
        device.put("id", "dev-001");
        device.put("hostname", "core-switch-01");
        device.put("ipAddress", "10.0.1.10");
        device.put("status", "ONLINE");
        devices.add(device);
        return ResponseEntity.ok(devices);
    }
}
