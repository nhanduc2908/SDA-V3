package com.soc.v3.plugins.core.api;

public interface Plugin {
    void start();
    void stop();
    void delete();
    String getId();
    String getVersion();
    String getDescription();
}
