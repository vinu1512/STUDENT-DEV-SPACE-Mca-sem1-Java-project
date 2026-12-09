package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;
import com.studentdevspace.model.User;
import org.mindrot.jbcrypt.BCrypt;

import java.sql.*;

public class UserDAO {

    /**
     * Enforce strict Kristu Jayanti College domain constraint:
     * Accepts @kjc.edu.in or @kristujayanti.com
     */
    public boolean isValidKJCEmail(String email) {
        if (email == null) return false;
        String normalized = email.trim().toLowerCase();
        return normalized.endsWith("@kjc.edu.in") || normalized.endsWith("@kristujayanti.com");
    }

    public boolean registerUser(User user, String plainPassword) throws SQLException {
        if (!isValidKJCEmail(user.getEmail())) {
            throw new IllegalArgumentException("Registration is restricted to Kristu Jayanti College (@kjc.edu.in / @kristujayanti.com)!");
        }

        String sql = "INSERT INTO users (full_name, email, password_hash, reg_number, department, batch_year, bio, role, reputation_score) " +
                     "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)";
        String hashedPassword = BCrypt.hashpw(plainPassword, BCrypt.gensalt(10));

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            stmt.setString(1, user.getFullName());
            stmt.setString(2, user.getEmail().trim().toLowerCase());
            stmt.setString(3, hashedPassword);
            stmt.setString(4, user.getRegNumber().trim().toUpperCase());
            stmt.setString(5, user.getDepartment() != null ? user.getDepartment() : "Computer Science");
            stmt.setInt(6, user.getBatchYear() > 0 ? user.getBatchYear() : 2026);
            stmt.setString(7, user.getBio() != null ? user.getBio() : "Jayantian Developer");
            stmt.setString(8, user.getRole() != null ? user.getRole() : "STUDENT");
            stmt.setInt(9, 10); // Initial welcome reputation

            int affected = stmt.executeUpdate();
            if (affected > 0) {
                try (ResultSet rs = stmt.getGeneratedKeys()) {
                    if (rs.next()) {
                        user.setId(rs.getInt(1));
                    }
                }
                return true;
            }
        }
        return false;
    }

    public User authenticateUser(String email, String plainPassword) throws SQLException {
        String sql = "SELECT * FROM users WHERE email = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setString(1, email.trim().toLowerCase());
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    String storedHash = rs.getString("password_hash");
                    if (BCrypt.checkpw(plainPassword, storedHash)) {
                        return mapResultSetToUser(rs);
                    }
                }
            }
        }
        return null;
    }

    public User getUserById(int userId) throws SQLException {
        String sql = "SELECT * FROM users WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setInt(1, userId);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return mapResultSetToUser(rs);
                }
            }
        }
        return null;
    }

    public boolean updateProfile(int userId, String fullName, String department, int batchYear, String bio) throws SQLException {
        String sql = "UPDATE users SET full_name = ?, department = ?, batch_year = ?, bio = ? WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setString(1, fullName);
            stmt.setString(2, department);
            stmt.setInt(3, batchYear);
            stmt.setString(4, bio);
            stmt.setInt(5, userId);
            return stmt.executeUpdate() > 0;
        }
    }

    public void adjustReputation(int userId, int points) throws SQLException {
        String sql = "UPDATE users SET reputation_score = reputation_score + ? WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setInt(1, points);
            stmt.setInt(2, userId);
            stmt.executeUpdate();
        }
    }

    private User mapResultSetToUser(ResultSet rs) throws SQLException {
        User u = new User();
        u.setId(rs.getInt("id"));
        u.setFullName(rs.getString("full_name"));
        u.setEmail(rs.getString("email"));
        u.setPasswordHash(rs.getString("password_hash"));
        u.setRegNumber(rs.getString("reg_number"));
        u.setDepartment(rs.getString("department"));
        u.setBatchYear(rs.getInt("batch_year"));
        u.setBio(rs.getString("bio"));
        u.setRole(rs.getString("role"));
        u.setReputationScore(rs.getInt("reputation_score"));
        u.setCreatedAt(rs.getTimestamp("created_at"));
        return u;
    }
}
