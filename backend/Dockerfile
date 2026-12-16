# syntax=docker/dockerfile:1
FROM eclipse-temurin:21-jdk AS build
WORKDIR /workspace
COPY .mvn .mvn
COPY mvnw pom.xml ./
RUN ./mvnw -q -B dependency:go-offline
COPY src src
RUN ./mvnw -q -B -DskipTests package

FROM eclipse-temurin:21-jre
WORKDIR /app
RUN useradd --system --no-create-home smartboard
COPY --from=build /workspace/target/*.jar app.jar
USER smartboard
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
