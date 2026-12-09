package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;

import java.sql.*;

public class VoteDAO {

    public int votePost(int userId, int postId, int voteValue) throws SQLException {
        // Enforce +1 or -1
        int sanitizedValue = voteValue >= 0 ? 1 : -1;

        String checkSql = "SELECT vote_value FROM votes WHERE user_id = ? AND post_id = ?";
        String insertSql = "INSERT INTO votes (user_id, post_id, vote_value) VALUES (?, ?, ?)";
        String updateSql = "UPDATE votes SET vote_value = ? WHERE user_id = ? AND post_id = ?";
        String deleteSql = "DELETE FROM votes WHERE user_id = ? AND post_id = ?";

        try (Connection conn = DBConnection.getConnection()) {
            Integer existingVote = null;
            try (PreparedStatement checkStmt = conn.prepareStatement(checkSql)) {
                checkStmt.setInt(1, userId);
                checkStmt.setInt(2, postId);
                try (ResultSet rs = checkStmt.executeQuery()) {
                    if (rs.next()) {
                        existingVote = rs.getInt(1);
                    }
                }
            }

            if (existingVote == null) {
                try (PreparedStatement insertStmt = conn.prepareStatement(insertSql)) {
                    insertStmt.setInt(1, userId);
                    insertStmt.setInt(2, postId);
                    insertStmt.setInt(3, sanitizedValue);
                    insertStmt.executeUpdate();
                }
            } else if (existingVote == sanitizedValue) {
                // Toggling the vote off if clicked again
                try (PreparedStatement deleteStmt = conn.prepareStatement(deleteSql)) {
                    deleteStmt.setInt(1, userId);
                    deleteStmt.setInt(2, postId);
                    deleteStmt.executeUpdate();
                }
            } else {
                try (PreparedStatement updateStmt = conn.prepareStatement(updateSql)) {
                    updateStmt.setInt(1, sanitizedValue);
                    updateStmt.setInt(2, userId);
                    updateStmt.setInt(3, postId);
                    updateStmt.executeUpdate();
                }
            }
        }

        // Return updated net sum
        String countSql = "SELECT COALESCE(SUM(vote_value), 0) FROM votes WHERE post_id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(countSql)) {
            stmt.setInt(1, postId);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return rs.getInt(1);
                }
            }
        }
        return 0;
    }
}
