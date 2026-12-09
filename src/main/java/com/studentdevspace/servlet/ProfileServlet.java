package com.studentdevspace.servlet;

import com.studentdevspace.dao.PostDAO;
import com.studentdevspace.dao.UserDAO;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;
import java.util.List;

@WebServlet("/profile")
public class ProfileServlet extends HttpServlet {

    private UserDAO userDAO;
    private PostDAO postDAO;

    @Override
    public void init() {
        userDAO = new UserDAO();
        postDAO = new PostDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        String userIdStr = request.getParameter("id");
        int targetUserId = (userIdStr != null && !userIdStr.trim().isEmpty()) 
                ? Integer.parseInt(userIdStr) 
                : currentUser.getId();

        try {
            User profileUser = userDAO.getUserById(targetUserId);
            if (profileUser == null) {
                response.sendRedirect(request.getContextPath() + "/feed");
                return;
            }

            List<Post> userPosts = postDAO.getPostsByUserId(targetUserId);

            request.setAttribute("profileUser", profileUser);
            request.setAttribute("userPosts", userPosts);
            request.setAttribute("isOwnProfile", currentUser.getId() == targetUserId);

            request.getRequestDispatcher("/profile.jsp").forward(request, response);
        } catch (SQLException e) {
            e.printStackTrace();
            response.sendRedirect(request.getContextPath() + "/feed");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        String fullName = request.getParameter("fullName");
        String department = request.getParameter("department");
        String batchYearStr = request.getParameter("batchYear");
        String bio = request.getParameter("bio");

        try {
            int batchYear = Integer.parseInt(batchYearStr);
            boolean updated = userDAO.updateProfile(currentUser.getId(), fullName, department, batchYear, bio);
            if (updated) {
                currentUser.setFullName(fullName);
                currentUser.setDepartment(department);
                currentUser.setBatchYear(batchYear);
                currentUser.setBio(bio);
                session.setAttribute("currentUser", currentUser);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }

        response.sendRedirect(request.getContextPath() + "/profile?id=" + currentUser.getId() + "&updated=true");
    }
}
