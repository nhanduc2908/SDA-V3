package com.soc.v3.brs;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

@SpringBootApplication
@EnableScheduling
public class BrsApplication {
    
    public static void main(String[] args) {
        SpringApplication.run(BrsApplication.class, args);
    }
}
