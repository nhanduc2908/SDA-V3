FROM openjdk:11-jre-slim
WORKDIR /app

# Install SSH client
RUN apt-get update && apt-get install -y \
    openssh-client \
    rdesktop \
    tightvncviewer \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy jar file
COPY target/roc-system-*.jar app.jar

# Copy configuration
COPY config /app/config
COPY data /app/data
COPY remote /app/remote

# Expose ports
EXPOSE 8085 22 3389 5900

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
