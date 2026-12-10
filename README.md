# Student Dev Space

Student Dev Space is a Java web application where students can share posts and code snippets, discuss content, bookmark posts, and receive notifications.

## Features

- User registration and login
- Post feed and post details
- Comments and voting
- Code snippet creation and browsing
- Bookmarks and notifications
- Code sandbox page

## Technology

- Java
- Maven
- Jakarta Servlets and JSP
- MySQL

## Prerequisites

- A JDK supported by the project configuration in `pom.xml`
- Apache Maven
- MySQL
- A Jakarta-compatible servlet container, such as Apache Tomcat

## Build and run

1. Create a MySQL database and apply [`schema.sql`](schema.sql).
2. Configure the application’s database connection with your database credentials.
3. Build the WAR:
   ```sh
   mvn clean package
