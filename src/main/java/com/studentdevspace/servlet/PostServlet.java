package com.studentdevspace.servlet;

import com.studentdevspace.dao.CommentDAO;
import com.studentdevspace.dao.PostDAO;
import com.studentdevspace.model.Comment;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;
import java.util.List;

@WebServlet({"/post", "/create-post", "/post/resolve"})
public class PostServlet extends HttpServlet {

    private PostDAO postDAO;
    private CommentDAO commentDAO;

    @Override
    public void init() {
        postDAO = new PostDAO();
        commentDAO = new CommentDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();

        if ("/create-post".equals(path)) {
            request.getRequestDispatcher("/create-post.jsp").forward(request, response);
            return;
        }

        String idStr = request.getParameter("id");
        if (idStr == null || idStr.trim().isEmpty()) {
            response.sendRedirect(request.getContextPath() + "/feed");
            return;
        }

        try {
            int postId = Integer.parseInt(idStr);
            HttpSession session = request.getSession(false);
            User currentUser = (User) (session != null ? session.getAttribute("currentUser") : null);
            Integer currentUserId = currentUser != null ? currentUser.getId() : null;

            postDAO.incrementViewCount(postId);
            Post post = postDAO.getPostById(postId, currentUserId);

            if (post == null) {
                response.sendRedirect(request.getContextPath() + "/feed");
                return;
            }

            List<Comment> comments = commentDAO.getCommentsByPostId(postId);
            request.setAttribute("post", post);
            request.setAttribute("comments", comments);

            request.getRequestDispatcher("/post-detail.jsp").forward(request, response);
        } catch (Exception e) {
            e.printStackTrace();
            response.sendRedirect(request.getContextPath() + "/feed");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();
        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        if ("/post/resolve".equals(path)) {
            int postId = Integer.parseInt(request.getParameter("postId"));
            boolean resolved = Boolean.parseBoolean(request.getParameter("resolved"));
            try {
                postDAO.toggleResolved(postId, resolved);
            } catch (SQLException e) {
                e.printStackTrace();
            }
            response.sendRedirect(request.getContextPath() + "/post?id=" + postId);
            return;
        }

        if ("/create-post".equals(path)) {
            String title = request.getParameter("title");
            String content = request.getParameter("content");
            String codeSnippet = request.getParameter("codeSnippet");
            String codeLanguage = request.getParameter("codeLanguage");
            String type = request.getParameter("type");
            String category = request.getParameter("category");

            Post post = new Post();
            post.setUserId(currentUser.getId());
            post.setTitle(title != null ? title.trim() : "");
            post.setContent(content != null ? content.trim() : "");
            post.setCodeSnippet(codeSnippet != null && !codeSnippet.trim().isEmpty() ? codeSnippet.trim() : null);
            post.setCodeLanguage(codeLanguage != null ? codeLanguage : "plaintext");
            post.setType(type != null ? type : "DOUBT");
            post.setCategory(category != null ? category : "Java & Servlets");
            post.setResolved(false);

            try {
                boolean success = postDAO.createPost(post);
                if (success) {
                    response.sendRedirect(request.getContextPath() + "/post?id=" + post.getId());
                } else {
                    request.setAttribute("errorMessage", "Failed to publish post.");
                    request.getRequestDispatcher("/create-post.jsp").forward(request, response);
                }
            } catch (SQLException e) {
                e.printStackTrace();
                request.setAttribute("errorMessage", "Database error: " + e.getMessage());
                request.getRequestDispatcher("/create-post.jsp").forward(request, response);
            }
        }
    }
}
