FROM openjdk:11-jre-slim
WORKDIR /app

# Install Redis CLI
RUN apt-get update && apt-get install -y redis-tools && rm -rf /var/lib/apt/lists/*

# Copy jar file
COPY target/cache-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY data /app/data

# Expose ports
EXPOSE 8082 6379

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
