package com.studentdevspace.config;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

/**
 * DBConnection - Thread-Safe Database Utility for KJC Student Dev Space.
 * Provides JDBC connections to the MySQL database instance.
 */
public class DBConnection {

    private static final String URL = "jdbc:mysql://localhost:3306/kjc_student_dev_space?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC&characterEncoding=UTF-8";
    private static final String USER = "root";
    private static final String PASSWORD = "root"; // MySQL root password

    static {
        try {
            // Load MySQL Connector/J Driver class
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            System.err.println("Fatal: MySQL JDBC Driver (com.mysql.cj.jdbc.Driver) missing from classpath!");
            e.printStackTrace();
        }
    }

    public static Connection getConnection() throws SQLException {
        return DriverManager.getConnection(URL, USER, PASSWORD);
    }
}
