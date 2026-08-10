package com.soc.v3.int.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import java.util.List;
import java.util.ArrayList;
import java.util.Map;

@RestController
@RequestMapping("/api/int/admin")
public class AdminController {
    
    @GetMapping("/users")
    public ResponseEntity<List<Map<String, Object>>> getUsers() {
        List<Map<String, Object>> users = new ArrayList<>();
        // Implementation
        return ResponseEntity.ok(users);
    }
    
    @PostMapping("/config/reload")
    public ResponseEntity<Map<String, String>> reloadConfig() {
        return ResponseEntity.ok(Map.of("status", "Configuration reloaded"));
    }
}
