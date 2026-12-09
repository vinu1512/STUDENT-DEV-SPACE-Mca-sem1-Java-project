package com.studentdevspace.servlet;

import com.studentdevspace.dao.NotificationDAO;
import com.studentdevspace.model.Notification;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;
import java.util.List;

@WebServlet("/notifications")
public class NotificationServlet extends HttpServlet {

    private NotificationDAO notificationDAO;

    @Override
    public void init() {
        notificationDAO = new NotificationDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        try {
            List<Notification> list = notificationDAO.getNotificationsByUserId(currentUser.getId());
            notificationDAO.markAllAsRead(currentUser.getId());
            session.setAttribute("unreadNotificationCount", 0);

            request.setAttribute("notifications", list);
            request.getRequestDispatcher("/notifications.jsp").forward(request, response);
        } catch (SQLException e) {
            e.printStackTrace();
            response.sendRedirect(request.getContextPath() + "/feed");
        }
    }
}
