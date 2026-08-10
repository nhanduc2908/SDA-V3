package com.soc.v3.roc;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

@SpringBootApplication
@EnableScheduling
public class RocApplication {
    
    public static void main(String[] args) {
        SpringApplication.run(RocApplication.class, args);
    }
}
