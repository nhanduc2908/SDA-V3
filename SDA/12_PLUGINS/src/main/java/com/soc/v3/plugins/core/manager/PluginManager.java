package com.soc.v3.plugins.core.manager;

import org.springframework.stereotype.Component;
import org.pf4j.PluginManager;
import org.pf4j.PluginWrapper;
import org.pf4j.DefaultPluginManager;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import javax.annotation.PostConstruct;
import java.util.List;
import java.util.stream.Collectors;

@Component
public class PluginManager {
    
    private static final Logger logger = LoggerFactory.getLogger(PluginManager.class);
    private final PluginManager pluginManager;
    
    public PluginManager() {
        this.pluginManager = new DefaultPluginManager();
        logger.info("PluginManager initialized");
    }
    
    @PostConstruct
    public void init() {
        loadPlugins();
        startPlugins();
    }
    
    public void loadPlugins() {
        logger.info("Loading plugins...");
        pluginManager.loadPlugins();
    }
    
    public void startPlugins() {
        logger.info("Starting plugins...");
        pluginManager.startPlugins();
    }
    
    public void stopPlugins() {
        logger.info("Stopping plugins...");
        pluginManager.stopPlugins();
    }
    
    public List<PluginWrapper> getPlugins() {
        return pluginManager.getPlugins();
    }
    
    public void unloadPlugin(String pluginId) {
        pluginManager.unloadPlugin(pluginId);
    }
}
