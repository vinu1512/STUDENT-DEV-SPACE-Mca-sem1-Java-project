package com.studentdevspace.servlet;

import com.studentdevspace.dao.CommentDAO;
import com.studentdevspace.dao.NotificationDAO;
import com.studentdevspace.dao.PostDAO;
import com.studentdevspace.dao.UserDAO;
import com.studentdevspace.model.Comment;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet({"/comment/add", "/comment/accept"})
public class CommentServlet extends HttpServlet {

    private CommentDAO commentDAO;
    private PostDAO postDAO;
    private NotificationDAO notificationDAO;
    private UserDAO userDAO;

    @Override
    public void init() {
        commentDAO = new CommentDAO();
        postDAO = new PostDAO();
        notificationDAO = new NotificationDAO();
        userDAO = new UserDAO();
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();
        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        if ("/comment/accept".equals(path)) {
            int commentId = Integer.parseInt(request.getParameter("commentId"));
            int postId = Integer.parseInt(request.getParameter("postId"));
            try {
                commentDAO.markAsAccepted(commentId, postId);
                Post post = postDAO.getPostById(postId, null);
                if (post != null) {
                    // Reward reputation points to accepted answer author
                    userDAO.adjustReputation(currentUser.getId(), 5);
                    notificationDAO.addNotification(
                        post.getUserId(),
                        currentUser.getId(),
                        postId,
                        currentUser.getFullName() + " accepted an answer on your post: " + post.getTitle(),
                        "SOLUTION"
                    );
                }
            } catch (SQLException e) {
                e.printStackTrace();
            }
            response.sendRedirect(request.getContextPath() + "/post?id=" + postId);
            return;
        }

        if ("/comment/add".equals(path)) {
            int postId = Integer.parseInt(request.getParameter("postId"));
            String content = request.getParameter("content");
            String codeSnippet = request.getParameter("codeSnippet");
            String codeLanguage = request.getParameter("codeLanguage");

            Comment comment = new Comment();
            comment.setPostId(postId);
            comment.setUserId(currentUser.getId());
            comment.setContent(content != null ? content.trim() : "");
            comment.setCodeSnippet(codeSnippet != null && !codeSnippet.trim().isEmpty() ? codeSnippet.trim() : null);
            comment.setCodeLanguage(codeLanguage != null ? codeLanguage : "plaintext");
            comment.setAccepted(false);

            try {
                boolean added = commentDAO.addComment(comment);
                if (added) {
                    userDAO.adjustReputation(currentUser.getId(), 2);
                    Post post = postDAO.getPostById(postId, null);
                    if (post != null && post.getUserId() != currentUser.getId()) {
                        notificationDAO.addNotification(
                            post.getUserId(),
                            currentUser.getId(),
                            postId,
                            currentUser.getFullName() + " posted a new response to your thread: " + post.getTitle(),
                            "COMMENT"
                        );
                    }
                }
            } catch (SQLException e) {
                e.printStackTrace();
            }

            response.sendRedirect(request.getContextPath() + "/post?id=" + postId);
        }
    }
}
