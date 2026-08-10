FROM openjdk:11-jre-slim
WORKDIR /app

# Copy jar file
COPY target/plugins-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY plugins /app/plugins

# Expose port
EXPOSE 8081

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
