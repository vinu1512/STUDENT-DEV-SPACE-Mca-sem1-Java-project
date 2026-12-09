package com.studentdevspace.dao;

import com.studentdevspace.config.DBConnection;
import com.studentdevspace.model.CodeSnippet;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class SnippetDAO {

    public boolean createSnippet(CodeSnippet snippet) throws SQLException {
        String sql = "INSERT INTO code_snippets (user_id, title, description, language, code_content, tags, is_public) " +
                     "VALUES (?, ?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            stmt.setInt(1, snippet.getUserId());
            stmt.setString(2, snippet.getTitle());
            stmt.setString(3, snippet.getDescription());
            stmt.setString(4, snippet.getLanguage() != null ? snippet.getLanguage() : "javascript");
            stmt.setString(5, snippet.getCodeContent());
            stmt.setString(6, snippet.getTags());
            stmt.setBoolean(7, snippet.isPublic());

            int affected = stmt.executeUpdate();
            if (affected > 0) {
                try (ResultSet rs = stmt.getGeneratedKeys()) {
                    if (rs.next()) {
                        snippet.setId(rs.getInt(1));
                    }
                }
                return true;
            }
        }
        return false;
    }

    public List<CodeSnippet> getAllPublicSnippets(String search) throws SQLException {
        List<CodeSnippet> list = new ArrayList<>();
        StringBuilder sql = new StringBuilder(
            "SELECT s.*, u.full_name " +
            "FROM code_snippets s " +
            "JOIN users u ON s.user_id = u.id " +
            "WHERE s.is_public = TRUE "
        );

        if (search != null && !search.trim().isEmpty()) {
            sql.append("AND (s.title LIKE ? OR s.description LIKE ? OR s.tags LIKE ?) ");
        }

        sql.append("ORDER BY s.created_at DESC LIMIT 50");

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql.toString())) {

            if (search != null && !search.trim().isEmpty()) {
                String term = "%" + search.trim() + "%";
                stmt.setString(1, term);
                stmt.setString(2, term);
                stmt.setString(3, term);
            }

            try (ResultSet rs = stmt.executeQuery()) {
                while (rs.next()) {
                    CodeSnippet s = new CodeSnippet();
                    s.setId(rs.getInt("id"));
                    s.setUserId(rs.getInt("user_id"));
                    s.setAuthorName(rs.getString("full_name"));
                    s.setTitle(rs.getString("title"));
                    s.setDescription(rs.getString("description"));
                    s.setLanguage(rs.getString("language"));
                    s.setCodeContent(rs.getString("code_content"));
                    s.setTags(rs.getString("tags"));
                    s.setPublic(rs.getBoolean("is_public"));
                    s.setForkCount(rs.getInt("fork_count"));
                    s.setCreatedAt(rs.getTimestamp("created_at"));
                    list.add(s);
                }
            }
        }
        return list;
    }

    public CodeSnippet getSnippetById(int id) throws SQLException {
        String sql = "SELECT s.*, u.full_name FROM code_snippets s JOIN users u ON s.user_id = u.id WHERE s.id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            stmt.setInt(1, id);
            try (ResultSet rs = stmt.executeQuery()) {
                if (rs.next()) {
                    CodeSnippet s = new CodeSnippet();
                    s.setId(rs.getInt("id"));
                    s.setUserId(rs.getInt("user_id"));
                    s.setAuthorName(rs.getString("full_name"));
                    s.setTitle(rs.getString("title"));
                    s.setDescription(rs.getString("description"));
                    s.setLanguage(rs.getString("language"));
                    s.setCodeContent(rs.getString("code_content"));
                    s.setTags(rs.getString("tags"));
                    s.setPublic(rs.getBoolean("is_public"));
                    s.setForkCount(rs.getInt("fork_count"));
                    s.setCreatedAt(rs.getTimestamp("created_at"));
                    return s;
                }
            }
        }
        return null;
    }
}
