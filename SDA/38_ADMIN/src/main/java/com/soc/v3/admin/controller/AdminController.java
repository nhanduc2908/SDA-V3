package com.soc.v3.admin.controller;

import com.soc.v3.admin.core.api.User;
import com.soc.v3.admin.core.api.Role;
import com.soc.v3.admin.core.api.AuditLog;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.time.Instant;
import java.util.*;

@RestController
@RequestMapping("/api/admin")
public class AdminController {
    
    @GetMapping("/users")
    public ResponseEntity<List<User>> getUsers() {
        List<User> users = Arrays.asList(
            User.builder()
                .id("user-001")
                .username("admin")
                .email("admin@soc.com")
                .fullName("System Administrator")
                .roles(Arrays.asList("ADMIN"))
                .enabled(true)
                .createdAt(Instant.now().minusDays(30))
                .lastLogin(Instant.now().minusMinutes(5))
                .build(),
            User.builder()
                .id("user-002")
                .username("manager")
                .email("manager@soc.com")
                .fullName("Manager")
                .roles(Arrays.asList("MANAGER"))
                .enabled(true)
                .createdAt(Instant.now().minusDays(15))
                .lastLogin(Instant.now().minusHours(2))
                .build()
        );
        return ResponseEntity.ok(users);
    }
    
    @PostMapping("/users")
    public ResponseEntity<Map<String, String>> createUser(@RequestBody Map<String, String> userData) {
        return ResponseEntity.ok(Map.of(
            "status", "User created",
            "id", "user-" + System.currentTimeMillis()
        ));
    }
    
    @PutMapping("/users/{userId}")
    public ResponseEntity<Map<String, String>> updateUser(
            @PathVariable String userId,
            @RequestBody Map<String, String> userData) {
        return ResponseEntity.ok(Map.of(
            "status", "User updated",
            "id", userId
        ));
    }
    
    @DeleteMapping("/users/{userId}")
    public ResponseEntity<Map<String, String>> deleteUser(@PathVariable String userId) {
        return ResponseEntity.ok(Map.of("status", "User deleted: " + userId));
    }
    
    @GetMapping("/roles")
    public ResponseEntity<List<Role>> getRoles() {
        List<Role> roles = Arrays.asList(
            Role.builder()
                .id("role-001")
                .name("ADMIN")
                .description("System Administrator")
                .permissions(Arrays.asList("ALL"))
                .enabled(true)
                .build(),
            Role.builder()
                .id("role-002")
                .name("MANAGER")
                .description("Manager")
                .permissions(Arrays.asList("MANAGE_USERS", "VIEW_REPORTS"))
                .enabled(true)
                .build()
        );
        return ResponseEntity.ok(roles);
    }
    
    @GetMapping("/audit")
    public ResponseEntity<List<AuditLog>> getAuditLog() {
        List<AuditLog> logs = Arrays.asList(
            AuditLog.builder()
                .id("audit-001")
                .action("USER_LOGIN")
                .resource("Authentication")
                .username("admin")
                .ipAddress("192.168.1.100")
                .status("SUCCESS")
                .timestamp(Instant.now().minusMinutes(10))
                .build(),
            AuditLog.builder()
                .id("audit-002")
                .action("USER_CREATE")
                .resource("User Management")
                .username("admin")
                .ipAddress("192.168.1.100")
                .details("Created user: manager")
                .status("SUCCESS")
                .timestamp(Instant.now().minusMinutes(5))
                .build()
        );
        return ResponseEntity.ok(logs);
    }
    
    @GetMapping("/system/config")
    public ResponseEntity<Map<String, Object>> getSystemConfig() {
        Map<String, Object> config = new HashMap<>();
        config.put("maintenanceMode", false);
        config.put("version", "1.0.0");
        config.put("uptime", System.currentTimeMillis());
        config.put("javaVersion", System.getProperty("java.version"));
        config.put("osName", System.getProperty("os.name"));
        return ResponseEntity.ok(config);
    }
    
    @PostMapping("/system/config/reload")
    public ResponseEntity<Map<String, String>> reloadConfig() {
        return ResponseEntity.ok(Map.of("status", "Configuration reloaded successfully"));
    }
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = new HashMap<>();
        health.put("status", "UP");
        health.put("module", "ADMIN");
        health.put("version", "1.0.0");
        return ResponseEntity.ok(health);
    }
}
