package com.soc.v3.plugins.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import com.soc.v3.plugins.core.manager.PluginManager;
import org.pf4j.PluginWrapper;
import lombok.RequiredArgsConstructor;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/plugins")
@RequiredArgsConstructor
public class PluginController {
    
    private final PluginManager pluginManager;
    
    @GetMapping("/plugins")
    public ResponseEntity<List<PluginWrapper>> getPlugins() {
        return ResponseEntity.ok(pluginManager.getPlugins());
    }
    
    @PostMapping("/plugins/{pluginId}/install")
    public ResponseEntity<Map<String, String>> installPlugin(@PathVariable String pluginId) {
        pluginManager.loadPlugins();
        return ResponseEntity.ok(Map.of("status", "Plugin installed successfully"));
    }
    
    @DeleteMapping("/plugins/{pluginId}")
    public ResponseEntity<Map<String, String>> uninstallPlugin(@PathVariable String pluginId) {
        pluginManager.unloadPlugin(pluginId);
        return ResponseEntity.ok(Map.of("status", "Plugin uninstalled successfully"));
    }
    
    @PostMapping("/plugins/reload")
    public ResponseEntity<Map<String, String>> reloadPlugins() {
        pluginManager.stopPlugins();
        pluginManager.loadPlugins();
        pluginManager.startPlugins();
        return ResponseEntity.ok(Map.of("status", "Plugins reloaded successfully"));
    }
}
