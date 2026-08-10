package com.soc.v3.plugins;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

@SpringBootApplication
@EnableScheduling
public class PluginsApplication {
    
    public static void main(String[] args) {
        SpringApplication.run(PluginsApplication.class, args);
    }
}
