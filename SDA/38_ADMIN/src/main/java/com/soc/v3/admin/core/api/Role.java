package com.soc.v3.admin.core.api;

import lombok.Builder;
import lombok.Data;
import java.util.List;

@Data
@Builder
public class Role {
    private String id;
    private String name;
    private String description;
    private List<String> permissions;
    private boolean enabled;
}
