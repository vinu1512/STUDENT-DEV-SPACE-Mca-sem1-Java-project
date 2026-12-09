package com.studentdevspace.servlet;

import com.studentdevspace.dao.NotificationDAO;
import com.studentdevspace.dao.PostDAO;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;
import java.util.List;

@WebServlet("/feed")
public class FeedServlet extends HttpServlet {

    private PostDAO postDAO;
    private NotificationDAO notificationDAO;

    @Override
    public void init() {
        postDAO = new PostDAO();
        notificationDAO = new NotificationDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) (session != null ? session.getAttribute("currentUser") : null);
        Integer currentUserId = currentUser != null ? currentUser.getId() : null;

        String typeFilter = request.getParameter("type");
        String categoryFilter = request.getParameter("category");
        String searchQuery = request.getParameter("q");

        try {
            List<Post> posts = postDAO.getAllPosts(typeFilter, categoryFilter, searchQuery, currentUserId);
            int totalDoubts = postDAO.countTotalDoubts();
            int resolvedDoubts = postDAO.countResolvedDoubts();

            if (currentUserId != null) {
                int unread = notificationDAO.getUnreadCount(currentUserId);
                session.setAttribute("unreadNotificationCount", unread);
            }

            request.setAttribute("posts", posts);
            request.setAttribute("selectedType", typeFilter != null ? typeFilter : "ALL");
            request.setAttribute("selectedCategory", categoryFilter != null ? categoryFilter : "ALL");
            request.setAttribute("searchQuery", searchQuery != null ? searchQuery : "");
            request.setAttribute("totalDoubts", totalDoubts);
            request.setAttribute("resolvedDoubts", resolvedDoubts);

            request.getRequestDispatcher("/feed.jsp").forward(request, response);
        } catch (SQLException e) {
            e.printStackTrace();
            request.setAttribute("errorMessage", "Error fetching community feed: " + e.getMessage());
            request.getRequestDispatcher("/feed.jsp").forward(request, response);
        }
    }
}
