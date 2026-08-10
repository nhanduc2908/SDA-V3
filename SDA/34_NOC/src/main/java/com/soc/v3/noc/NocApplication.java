package com.soc.v3.noc;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

@SpringBootApplication
@EnableScheduling
public class NocApplication {
    public static void main(String[] args) {
        SpringApplication.run(NocApplication.class, args);
    }
}
