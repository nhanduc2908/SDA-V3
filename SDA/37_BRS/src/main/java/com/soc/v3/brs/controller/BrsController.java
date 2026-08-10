package com.soc.v3.brs.controller;

import com.soc.v3.brs.core.api.BackupJob;
import com.soc.v3.brs.core.api.RestoreJob;
import com.soc.v3.brs.core.backup.BackupService;
import com.soc.v3.brs.core.recovery.RestoreService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

import java.util.*;

@RestController
@RequestMapping("/api/brs")
@RequiredArgsConstructor
public class BrsController {
    
    private final BackupService backupService;
    private final RestoreService restoreService;
    
    @GetMapping("/backup/jobs")
    public ResponseEntity<List<BackupJob>> getBackupJobs() {
        return ResponseEntity.ok(backupService.getBackupJobs());
    }
    
    @PostMapping("/backup/{policyId}")
    public ResponseEntity<BackupJob> createBackup(@PathVariable String policyId) {
        return ResponseEntity.ok(backupService.performBackup("FULL"));
    }
    
    @PostMapping("/backup/clean")
    public ResponseEntity<Map<String, String>> cleanBackups() {
        backupService.cleanOldBackups();
        return ResponseEntity.ok(Map.of("status", "Backups cleaned"));
    }
    
    @PostMapping("/restore/{backupId}")
    public ResponseEntity<RestoreJob> restoreBackup(@PathVariable String backupId) {
        return ResponseEntity.ok(restoreService.restoreBackup(backupId));
    }
    
    @GetMapping("/restore/jobs")
    public ResponseEntity<List<RestoreJob>> getRestoreJobs() {
        return ResponseEntity.ok(restoreService.getRestoreJobs());
    }
    
    @GetMapping("/policies")
    public ResponseEntity<List<Map<String, Object>>> getPolicies() {
        List<Map<String, Object>> policies = new ArrayList<>();
        Map<String, Object> policy = new HashMap<>();
        policy.put("id", "policy-001");
        policy.put("name", "Production Backup");
        policy.put("type", "FULL");
        policy.put("schedule", "0 0 2 * * *");
        policy.put("enabled", true);
        policies.add(policy);
        return ResponseEntity.ok(policies);
    }
    
    @PostMapping("/policies")
    public ResponseEntity<Map<String, String>> createPolicy(@RequestBody Map<String, String> policy) {
        return ResponseEntity.ok(Map.of("status", "Policy created", "id", "policy-" + System.currentTimeMillis()));
    }
    
    @GetMapping("/storage")
    public ResponseEntity<List<Map<String, Object>>> getStorageLocations() {
        List<Map<String, Object>> storage = new ArrayList<>();
        Map<String, Object> location = new HashMap<>();
        location.put("id", "storage-001");
        location.put("name", "Local Storage");
        location.put("type", "LOCAL");
        location.put("path", "data/backups");
        location.put("total", 107374182400L);
        location.put("used", 53687091200L);
        storage.add(location);
        return ResponseEntity.ok(storage);
    }
    
    @GetMapping("/alerts")
    public ResponseEntity<List<Map<String, Object>>> getAlerts() {
        List<Map<String, Object>> alerts = new ArrayList<>();
        Map<String, Object> alert = new HashMap<>();
        alert.put("id", "alert-001");
        alert.put("name", "Backup Failure");
        alert.put("severity", "CRITICAL");
        alert.put("status", "ACTIVE");
        alert.put("timestamp", new Date());
        alerts.add(alert);
        return ResponseEntity.ok(alerts);
    }
    
    @GetMapping("/reports")
    public ResponseEntity<List<Map<String, Object>>> getReports() {
        List<Map<String, Object>> reports = new ArrayList<>();
        Map<String, Object> report = new HashMap<>();
        report.put("id", "report-001");
        report.put("name", "Backup Summary");
        report.put("date", new Date());
        report.put("status", "GENERATED");
        reports.add(report);
        return ResponseEntity.ok(reports);
    }
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> health = new HashMap<>();
        health.put("status", "UP");
        health.put("module", "BRS");
        health.put("version", "1.0.0");
        return ResponseEntity.ok(health);
    }
}
