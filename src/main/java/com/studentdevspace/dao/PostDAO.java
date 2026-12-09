package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;
import com.studentdevspace.model.Post;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class PostDAO {

    public boolean createPost(Post post) throws SQLException {
        String sql = "INSERT INTO posts (user_id, title, content, code_snippet, code_language, type, category, is_resolved) " +
                     "VALUES (?, ?, ?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            stmt.setInt(1, post.getUserId());
            stmt.setString(2, post.getTitle());
            stmt.setString(3, post.getContent());
            stmt.setString(4, post.getCodeSnippet());
            stmt.setString(5, post.getCodeLanguage() != null ? post.getCodeLanguage() : "plaintext");
            stmt.setString(6, post.getType() != null ? post.getType() : "DOUBT");
            stmt.setString(7, post.getCategory() != null ? post.getCategory() : "General Tech");
            stmt.setBoolean(8, post.isResolved());

            int affected = stmt.executeUpdate();
            if (affected > 0) {
                try (ResultSet rs = stmt.getGeneratedKeys()) {
                    if (rs.next()) {
                        post.setId(rs.getInt(1));
                    }
                }
                return true;
            }
        }
        return false;
    }

    public List<Post> getAllPosts(String typeFilter, String categoryFilter, String searchQuery, Integer currentUserId) throws SQLException {
        List<Post> list = new ArrayList<>();
        StringBuilder sql = new StringBuilder(
            "SELECT p.*, u.full_name, u.reg_number, u.role, " +
            "COALESCE(SUM(v.vote_value), 0) AS vote_count, " +
            "(SELECT COUNT(*) FROM comments c WHERE c.post_id = p.id) AS comment_count "
        );

        if (currentUserId != null) {
            sql.append(", (SELECT COUNT(*) FROM bookmarks bm WHERE bm.post_id = p.id AND bm.user_id = ?) AS is_bookmarked ");
        } else {
            sql.append(", 0 AS is_bookmarked ");
        }

        sql.append(
            "FROM posts p " +
            "JOIN users u ON p.user_id = u.id " +
            "LEFT JOIN votes v ON p.id = v.post_id " +
            "WHERE 1=1 "
        );

        List<Object> params = new ArrayList<>();
        if (currentUserId != null) {
            params.add(currentUserId);
        }

        if (typeFilter != null && !typeFilter.trim().isEmpty() && !typeFilter.equalsIgnoreCase("ALL")) {
            sql.append("AND p.type = ? ");
            params.add(typeFilter.trim().toUpperCase());
        }

        if (categoryFilter != null && !categoryFilter.trim().isEmpty() && !categoryFilter.equalsIgnoreCase("ALL")) {
            sql.append("AND p.category = ? ");
            params.add(categoryFilter.trim());
        }

        if (searchQuery != null && !searchQuery.trim().isEmpty()) {
            sql.append("AND (p.title LIKE ? OR p.content LIKE ? OR p.code_snippet LIKE ?) ");
            String term = "%" + searchQuery.trim() + "%";
            params.add(term);
            params.add(term);
            params.add(term);
        }

        sql.append("GROUP BY p.id ORDER BY p.created_at DESC");

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql.toString())) {

            for (int i = 0; i < params.size(); i++) {
                stmt.setObject(i + 1, params.get(i));
            }

            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    list.add(mapResultSetToPost(rs));
                }
            }
        }
        return list;
    }

    public Post getPostById(int postId, Integer currentUserId) throws SQLException {
        StringBuilder sql = new StringBuilder(
            "SELECT p.*, u.full_name, u.reg_number, u.role, " +
            "COALESCE(SUM(v.vote_value), 0) AS vote_count, " +
            "(SELECT COUNT(*) FROM comments c WHERE c.post_id = p.id) AS comment_count "
        );

        if (currentUserId != null) {
            sql.append(", (SELECT COUNT(*) FROM bookmarks bm WHERE bm.post_id = p.id AND bm.user_id = ?) AS is_bookmarked ");
        } else {
            sql.append(", 0 AS is_bookmarked ");
        }

        sql.append(
            "FROM posts p " +
            "JOIN users u ON p.user_id = u.id " +
            "LEFT JOIN votes v ON p.id = v.post_id " +
            "WHERE p.id = ? " +
            "GROUP BY p.id"
        );

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql.toString())) {

            int paramIdx = 1;
            if (currentUserId != null) {
                stmt.setInt(paramIdx++, currentUserId);
            }
            stmt.setInt(paramIdx, postId);

            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    return mapResultSetToPost(rs);
                }
            }
        }
        return null;
    }

    public List<Post> getPostsByUserId(int userId) throws SQLException {
        List<Post> list = new ArrayList<>();
        String sql = "SELECT p.*, u.full_name, u.reg_number, u.role, " +
                     "COALESCE(SUM(v.vote_value), 0) AS vote_count, " +
                     "(SELECT COUNT(*) FROM comments c WHERE c.post_id = p.id) AS comment_count, " +
                     "0 AS is_bookmarked " +
                     "FROM posts p " +
                     "JOIN users u ON p.user_id = u.id " +
                     "LEFT JOIN votes v ON p.id = v.post_id " +
                     "WHERE p.user_id = ? " +
                     "GROUP BY p.id ORDER BY p.created_at DESC";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setInt(1, userId);
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    list.add(mapResultSetToPost(rs));
                }
            }
        }
        return list;
    }

    public void incrementViewCount(int postId) throws SQLException {
        String sql = "UPDATE posts SET view_count = view_count + 1 WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setInt(1, postId);
            stmt.executeUpdate();
        }
    }

    public boolean toggleResolved(int postId, boolean isResolved) throws SQLException {
        String sql = "UPDATE posts SET is_resolved = ? WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setBoolean(1, isResolved);
            stmt.setInt(2, postId);
            return stmt.executeUpdate() > 0;
        }
    }

    public int countTotalDoubts() throws SQLException {
        String sql = "SELECT COUNT(*) FROM posts WHERE type = 'DOUBT'";
        try (Connection conn = DBConnection.getConnection();
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery(sql)) {
            return rs.next() ? rs.getInt(1) : 0;
        }
    }

    public int countResolvedDoubts() throws SQLException {
        String sql = "SELECT COUNT(*) FROM posts WHERE type = 'DOUBT' AND is_resolved = TRUE";
        try (Connection conn = DBConnection.getConnection();
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery(sql)) {
            return rs.next() ? rs.getInt(1) : 0;
        }
    }

    private Post mapResultSetToPost(ResultSet rs) throws SQLException {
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
        p.setBookmarkedByCurrentUser(rs.getInt("is_bookmarked") > 0);
        p.setCreatedAt(rs.getTimestamp("created_at"));
        return p;
    }
}
