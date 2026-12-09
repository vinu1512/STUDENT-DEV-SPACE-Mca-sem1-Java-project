package com.studentdevspace.servlet;

import com.studentdevspace.dao.NotificationDAO;
import com.studentdevspace.dao.UserDAO;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet({"/login", "/register", "/logout"})
public class AuthServlet extends HttpServlet {

    private UserDAO userDAO;
    private NotificationDAO notificationDAO;

    @Override
    public void init() {
        userDAO = new UserDAO();
        notificationDAO = new NotificationDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();

        if ("/logout".equals(path)) {
            HttpSession session = request.getSession(false);
            if (session != null) {
                session.invalidate();
            }
            response.sendRedirect(request.getContextPath() + "/login?msg=logged_out");
            return;
        }

        if ("/register".equals(path)) {
            request.getRequestDispatcher("/register.jsp").forward(request, response);
        } else {
            request.getRequestDispatcher("/login.jsp").forward(request, response);
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();

        if ("/login".equals(path)) {
            handleLogin(request, response);
        } else if ("/register".equals(path)) {
            handleRegister(request, response);
        }
    }

    private void handleLogin(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String email = request.getParameter("email");
        String password = request.getParameter("password");

        if (email == null || password == null || email.trim().isEmpty() || password.trim().isEmpty()) {
            request.setAttribute("errorMessage", "Email and Password are required.");
            request.getRequestDispatcher("/login.jsp").forward(request, response);
            return;
        }

        try {
            User user = userDAO.authenticateUser(email, password);
            if (user != null) {
                HttpSession session = request.getSession(true);
                session.setAttribute("currentUser", user);

                // Fetch initial unread notification count
                try {
                    int unreadCount = notificationDAO.getUnreadCount(user.getId());
                    session.setAttribute("unreadNotificationCount", unreadCount);
                } catch (SQLException ignored) {}

                response.sendRedirect(request.getContextPath() + "/feed");
            } else {
                request.setAttribute("errorMessage", "Invalid college email or password. Please try again.");
                request.getRequestDispatcher("/login.jsp").forward(request, response);
            }
        } catch (SQLException e) {
            e.printStackTrace();
            request.setAttribute("errorMessage", "Database error: " + e.getMessage());
            request.getRequestDispatcher("/login.jsp").forward(request, response);
        }
    }

    private void handleRegister(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String fullName = request.getParameter("fullName");
        String email = request.getParameter("email");
        String regNumber = request.getParameter("regNumber");
        String department = request.getParameter("department");
        String batchYearStr = request.getParameter("batchYear");
        String password = request.getParameter("password");
        String bio = request.getParameter("bio");

        if (!userDAO.isValidKJCEmail(email)) {
            request.setAttribute("errorMessage", "Registration is restricted to Kristu Jayanti College emails (@kjc.edu.in / @kristujayanti.com).");
            request.getRequestDispatcher("/register.jsp").forward(request, response);
            return;
        }

        User u = new User();
        u.setFullName(fullName != null ? fullName.trim() : "");
        u.setEmail(email != null ? email.trim().toLowerCase() : "");
        u.setRegNumber(regNumber != null ? regNumber.trim().toUpperCase() : "");
        u.setDepartment(department);
        try {
            u.setBatchYear(Integer.parseInt(batchYearStr));
        } catch (Exception e) {
            u.setBatchYear(2026);
        }
        u.setBio(bio != null && !bio.trim().isEmpty() ? bio.trim() : "Jayantian Developer");
        u.setRole("STUDENT");

        try {
            boolean success = userDAO.registerUser(u, password);
            if (success) {
                HttpSession session = request.getSession(true);
                session.setAttribute("currentUser", u);
                session.setAttribute("unreadNotificationCount", 0);
                response.sendRedirect(request.getContextPath() + "/feed");
            } else {
                request.setAttribute("errorMessage", "Registration failed. An account with this email or register number already exists.");
                request.getRequestDispatcher("/register.jsp").forward(request, response);
            }
        } catch (SQLException e) {
            e.printStackTrace();
            request.setAttribute("errorMessage", "Database error during registration: " + e.getMessage());
            request.getRequestDispatcher("/register.jsp").forward(request, response);
        }
    }
}
