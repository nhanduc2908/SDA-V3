package com.soc.v3.int.model;

import lombok.Data;
import java.util.Map;

@Data
public class IntegrationRequest {
    private String source;
    private String target;
    private String transformer;
    private Map<String, Object> data;
}
