FROM openjdk:11-jre-slim
WORKDIR /app

# Install utilities
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy jar file
COPY target/admin-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY data /app/data

# Expose ports
EXPOSE 8088

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
