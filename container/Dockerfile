# Multi-stage Dockerfile for Spring PetClinic
FROM maven:3.9-eclipse-temurin-17 AS build
WORKDIR /workspace

COPY apps/spring-petclinic/pom.xml ./pom.xml
RUN mvn -B dependency:go-offline

COPY apps/spring-petclinic/src ./src
RUN mvn -B clean package -DskipTests=false

FROM eclipse-temurin:17-jre-alpine AS runtime
WORKDIR /app

RUN addgroup -S appgroup && adduser -S appuser -G appgroup
COPY --from=build /workspace/target/*.jar /app/app.jar

ENV JAVA_OPTS="-XX:MaxRAMPercentage=75.0 -XX:+UseContainerSupport"
ENV SPRING_PROFILES_ACTIVE="default"
EXPOSE 8080

USER appuser
ENTRYPOINT ["sh", "-c", "java $JAVA_OPTS -jar /app/app.jar"]
