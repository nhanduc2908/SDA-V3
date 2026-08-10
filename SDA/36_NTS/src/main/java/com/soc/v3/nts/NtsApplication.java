package com.soc.v3.nts;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

@SpringBootApplication
@EnableScheduling
public class NtsApplication {
    
    public static void main(String[] args) {
        SpringApplication.run(NtsApplication.class, args);
    }
}
