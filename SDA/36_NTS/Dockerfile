FROM openjdk:11-jre-slim
WORKDIR /app

# Install NTP and utilities
RUN apt-get update && apt-get install -y \
    ntp \
    ntpdate \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy jar file
COPY target/nts-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY data /app/data
COPY ntp /app/ntp

# Expose ports
EXPOSE 8086 123

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
