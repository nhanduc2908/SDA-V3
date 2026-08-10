package com.soc.v3.admin.core.api;

import lombok.Builder;
import lombok.Data;
import java.time.Instant;
import java.util.List;

@Data
@Builder
public class User {
    private String id;
    private String username;
    private String email;
    private String fullName;
    private String password;
    private List<String> roles;
    private boolean enabled;
    private boolean locked;
    private Instant createdAt;
    private Instant lastLogin;
    private Instant passwordChangedAt;
    private int loginAttempts;
    private boolean forcePasswordChange;
}
