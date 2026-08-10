FROM openjdk:11-jre-slim
WORKDIR /app

# Install backup utilities
RUN apt-get update && apt-get install -y \
    tar \
    gzip \
    zip \
    bzip2 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy jar file
COPY target/brs-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY data /app/data
COPY backup /app/backup

# Expose ports
EXPOSE 8087

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
