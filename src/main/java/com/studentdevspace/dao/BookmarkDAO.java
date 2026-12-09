package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;
import com.studentdevspace.model.Post;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class BookmarkDAO {

    public boolean toggleBookmark(int userId, int postId) throws SQLException {
        if (isBookmarked(userId, postId)) {
            String deleteSql = "DELETE FROM bookmarks WHERE user_id = ? AND post_id = ?";
            try (Connection conn = DBConnection.getConnection();
                 PreparedStatement stmt = conn.prepareStatement(deleteSql)) {
                stmt.setInt(1, userId);
                stmt.setInt(2, postId);
                stmt.executeUpdate();
            }
            return false; // Now removed
        } else {
            String insertSql = "INSERT INTO bookmarks (user_id, post_id) VALUES (?, ?)";
            try (Connection conn = DBConnection.getConnection();
                 PreparedStatement stmt = conn.prepareStatement(insertSql)) {
                stmt.setInt(1, userId);
                stmt.setInt(2, postId);
                stmt.executeUpdate();
            }
            return true; // Now saved
        }
    }

    public boolean isBookmarked(int userId, int postId) throws SQLException {
        String sql = "SELECT COUNT(*) FROM bookmarks WHERE user_id = ? AND post_id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setInt(1, userId);
            stmt.setInt(2, postId);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return rs.getInt(1) > 0;
                }
            }
        }
        return false;
    }

    public List<Post> getBookmarkedPosts(int userId) throws SQLException {
        List<Post> list = new ArrayList<>();
        String sql = "SELECT p.*, u.full_name, u.reg_number, u.role, " +
                     "COALESCE(SUM(v.vote_value), 0) AS vote_count, " +
                     "(SELECT COUNT(*) FROM comments c WHERE c.post_id = p.id) AS comment_count, " +
                     "1 AS is_bookmarked " +
                     "FROM bookmarks bm " +
                     "JOIN posts p ON bm.post_id = p.id " +
                     "JOIN users u ON p.user_id = u.id " +
                     "LEFT JOIN votes v ON p.id = v.post_id " +
                     "WHERE bm.user_id = ? " +
                     "GROUP BY p.id ORDER BY bm.created_at DESC";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setInt(1, userId);
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    Post p = new Post();
                    p.setId(rs.getInt("id"));
                    p.setUserId(rs.getInt("user_id"));
                    p.setAuthorName(rs.getString("full_name"));
                    p.setAuthorRegNo(rs.getString("reg_number"));
                    p.setAuthorRole(rs.getString("role"));
                    p.setTitle(rs.getString("title"));
                    p.setContent(rs.getString("content"));
                    p.setCodeSnippet(rs.getString("code_snippet"));
                    p.setCodeLanguage(rs.getString("code_language"));
                    p.setType(rs.getString("type"));
                    p.setCategory(rs.getString("category"));
                    p.setResolved(rs.getBoolean("is_resolved"));
                    p.setViewCount(rs.getInt("view_count"));
                    p.setVoteCount(rs.getInt("vote_count"));
                    p.setCommentCount(rs.getInt("comment_count"));
                    p.setBookmarkedByCurrentUser(true);
                    p.setCreatedAt(rs.getTimestamp("created_at"));
                    list.add(p);
                }
            }
        }
        return list;
    }
}
