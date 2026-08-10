FROM openjdk:11-jre-slim
WORKDIR /app

# Copy jar file
COPY target/int-system-*.jar app.jar

# Copy configuration
COPY config /app/config

# Expose port
EXPOSE 8080

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
