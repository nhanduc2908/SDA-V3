package com.soc.v3.plugins.config;

import org.springframework.context.annotation.Configuration;
import org.springframework.beans.factory.annotation.Value;
import javax.annotation.PostConstruct;
import lombok.extern.slf4j.Slf4j;

@Configuration
@Slf4j
public class PluginConfig {
    
    @Value("${plugins.enabled:true}")
    private boolean pluginsEnabled;
    
    @Value("${plugins.directory:plugins/installed}")
    private String pluginsDirectory;
    
    @Value("${plugins.auto-load:true}")
    private boolean autoLoad;
    
    @PostConstruct
    public void init() {
        log.info("Plugin Configuration:");
        log.info("  - Enabled: {}", pluginsEnabled);
        log.info("  - Directory: {}", pluginsDirectory);
        log.info("  - Auto Load: {}", autoLoad);
    }
}
