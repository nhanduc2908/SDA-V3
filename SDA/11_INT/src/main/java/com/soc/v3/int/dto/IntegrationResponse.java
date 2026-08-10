package com.soc.v3.int.dto;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class IntegrationResponse {
    private String id;
    private String status;
    private String message;
    private LocalDateTime timestamp;
}
