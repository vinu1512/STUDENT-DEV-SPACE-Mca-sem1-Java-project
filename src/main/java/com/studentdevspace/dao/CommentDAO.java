package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;
import com.studentdevspace.model.Comment;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class CommentDAO {

    public boolean addComment(Comment comment) throws SQLException {
        String sql = "INSERT INTO comments (post_id, user_id, content, code_snippet, code_language, is_accepted) " +
                     "VALUES (?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            stmt.setInt(1, comment.getPostId());
            stmt.setInt(2, comment.getUserId());
            stmt.setString(3, comment.getContent());
            stmt.setString(4, comment.getCodeSnippet());
            stmt.setString(5, comment.getCodeLanguage() != null ? comment.getCodeLanguage() : "plaintext");
            stmt.setBoolean(6, comment.isAccepted());

            int affected = stmt.executeUpdate();
            if (affected > 0) {
                try (ResultSet rs = stmt.getGeneratedKeys()) {
                    if (rs.next()) {
                        comment.setId(rs.getInt(1));
                    }
                }
                return true;
            }
        }
        return false;
    }

    public List<Comment> getCommentsByPostId(int postId) throws SQLException {
        List<Comment> list = new ArrayList<>();
        String sql = "SELECT c.*, u.full_name, u.reg_number, u.role, " +
                     "COALESCE(SUM(v.vote_value), 0) AS vote_count " +
                     "FROM comments c " +
                     "JOIN users u ON c.user_id = u.id " +
                     "LEFT JOIN votes v ON c.id = v.comment_id " +
                     "WHERE c.post_id = ? " +
                     "GROUP BY c.id " +
                     "ORDER BY c.is_accepted DESC, vote_count DESC, c.created_at ASC";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {

            stmt.setInt(1, postId);
            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    Comment c = new Comment();
                    c.setId(rs.getInt("id"));
                    c.setPostId(rs.getInt("post_id"));
                    c.setUserId(rs.getInt("user_id"));
                    c.setAuthorName(rs.getString("full_name"));
                    c.setAuthorRegNo(rs.getString("reg_number"));
                    c.setAuthorRole(rs.getString("role"));
                    c.setContent(rs.getString("content"));
                    c.setCodeSnippet(rs.getString("code_snippet"));
                    c.setCodeLanguage(rs.getString("code_language"));
                    c.setAccepted(rs.getBoolean("is_accepted"));
                    c.setVoteCount(rs.getInt("vote_count"));
                    c.setCreatedAt(rs.getTimestamp("created_at"));
                    list.add(c);
                }
            }
        }
        return list;
    }

    public void markAsAccepted(int commentId, int postId) throws SQLException {
        String resetSql = "UPDATE comments SET is_accepted = FALSE WHERE post_id = ?";
        String acceptSql = "UPDATE comments SET is_accepted = TRUE WHERE id = ?";
        String resolvePostSql = "UPDATE posts SET is_resolved = TRUE WHERE id = ?";

        try (Connection conn = DBConnection.getConnection()) {
            conn.setAutoCommit(false);
            try (PreparedStatement stmtReset = conn.prepareStatement(resetSql);
                 PreparedStatement stmtAccept = conn.prepareStatement(acceptSql);
                 PreparedStatement stmtResolve = conn.prepareStatement(resolvePostSql)) {

                stmtReset.setInt(1, postId);
                stmtReset.executeUpdate();

                stmtAccept.setInt(1, commentId);
                stmtAccept.executeUpdate();

                stmtResolve.setInt(1, postId);
                stmtResolve.executeUpdate();

                conn.commit();
            } catch (SQLException e) {
                conn.rollback();
                throw e;
            }
        }
    }
}
