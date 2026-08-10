package com.soc.v3.int.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/int")
public class IntegrationController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("module", "INT");
        response.put("version", "1.0.0");
        return ResponseEntity.ok(response);
    }
    
    @PostMapping("/integrate")
    public ResponseEntity<Map<String, Object>> integrate(@RequestBody Map<String, Object> request) {
        Map<String, Object> response = new HashMap<>();
        response.put("id", "INT-" + System.currentTimeMillis());
        response.put("status", "SUCCESS");
        response.put("message", "Integration completed");
        return ResponseEntity.ok(response);
    }
}
