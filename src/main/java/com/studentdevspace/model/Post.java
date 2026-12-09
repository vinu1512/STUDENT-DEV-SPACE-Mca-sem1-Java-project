package com.studentdevspace.model;

import java.sql.Timestamp;

public class Post {
    private int id;
    private int userId;
    private int categoryId;
    private String authorName;
    private String authorRegNo;
    private String authorRole;
    private String title;
    private String content;
    private String codeSnippet;
    private String codeLanguage;
    private String type; // 'DOUBT' or 'TECH_TALK'
    private String category;
    private boolean isResolved;
    private int viewCount;
    private int voteCount;
    private int commentCount;
    private boolean isBookmarkedByCurrentUser;
    private Timestamp createdAt;

    public Post() {}

    public int getId() { return id; }
    public void setId(int id) { this.id = id; }

    public int getUserId() { return userId; }
    public void setUserId(int userId) { this.userId = userId; }

    public int getCategoryId() { return categoryId; }
    public void setCategoryId(int categoryId) { this.categoryId = categoryId; }

    public String getAuthorName() { return authorName; }
    public void setAuthorName(String authorName) { this.authorName = authorName; }

    public String getAuthorRegNo() { return authorRegNo; }
    public void setAuthorRegNo(String authorRegNo) { this.authorRegNo = authorRegNo; }

    public String getAuthorRole() { return authorRole; }
    public void setAuthorRole(String authorRole) { this.authorRole = authorRole; }

    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }

    public String getContent() { return content; }
    public void setContent(String content) { this.content = content; }

    public String getCodeSnippet() { return codeSnippet; }
    public void setCodeSnippet(String codeSnippet) { this.codeSnippet = codeSnippet; }

    public String getCodeLanguage() { return codeLanguage; }
    public void setCodeLanguage(String codeLanguage) { this.codeLanguage = codeLanguage; }

    public String getType() { return type; }
    public void setType(String type) { this.type = type; }

    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }

    public boolean isResolved() { return isResolved; }
    public void setResolved(boolean resolved) { isResolved = resolved; }

    public int getViewCount() { return viewCount; }
    public void setViewCount(int viewCount) { this.viewCount = viewCount; }

    public int getVoteCount() { return voteCount; }
    public void setVoteCount(int voteCount) { this.voteCount = voteCount; }

    public int getCommentCount() { return commentCount; }
    public void setCommentCount(int commentCount) { this.commentCount = commentCount; }

    public boolean isBookmarkedByCurrentUser() { return isBookmarkedByCurrentUser; }
    public void setBookmarkedByCurrentUser(boolean bookmarkedByCurrentUser) { isBookmarkedByCurrentUser = bookmarkedByCurrentUser; }

    public Timestamp getCreatedAt() { return createdAt; }
    public void setCreatedAt(Timestamp createdAt) { this.createdAt = createdAt; }
}
