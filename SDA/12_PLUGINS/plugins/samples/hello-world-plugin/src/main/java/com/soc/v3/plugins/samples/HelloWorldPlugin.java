package com.soc.v3.plugins.samples;

import org.pf4j.Plugin;
import org.pf4j.PluginWrapper;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class HelloWorldPlugin extends Plugin {
    
    private static final Logger logger = LoggerFactory.getLogger(HelloWorldPlugin.class);
    
    public HelloWorldPlugin(PluginWrapper wrapper) {
        super(wrapper);
    }
    
    @Override
    public void start() {
        logger.info("Hello World Plugin started!");
        System.out.println("Hello World Plugin is running!");
    }
    
    @Override
    public void stop() {
        logger.info("Hello World Plugin stopped!");
        System.out.println("Hello World Plugin is stopping!");
    }
    
    @Override
    public void delete() {
        logger.info("Hello World Plugin deleted!");
        System.out.println("Hello World Plugin is being deleted!");
    }
}
