package com.studentdevspace.servlet;

import com.studentdevspace.dao.BookmarkDAO;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.SQLException;
import java.util.List;

@WebServlet({"/bookmark", "/bookmarks"})
public class BookmarkServlet extends HttpServlet {

    private BookmarkDAO bookmarkDAO;

    @Override
    public void init() {
        bookmarkDAO = new BookmarkDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        try {
            List<Post> savedPosts = bookmarkDAO.getBookmarkedPosts(currentUser.getId());
            request.setAttribute("savedPosts", savedPosts);
            request.getRequestDispatcher("/bookmarks.jsp").forward(request, response);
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

        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String postIdStr = request.getParameter("postId");
        if (postIdStr == null) {
            out.print("{\"success\": false, \"message\": \"Missing postId\"}");
            return;
        }

        try {
            int postId = Integer.parseInt(postIdStr);
            boolean isBookmarked = bookmarkDAO.toggleBookmark(currentUser.getId(), postId);
            out.print("{\"success\": true, \"isBookmarked\": " + isBookmarked + "}");
        } catch (SQLException e) {
            e.printStackTrace();
            out.print("{\"success\": false, \"message\": \"" + e.getMessage() + "\"}");
        }
    }
}
