package com.studentdevspace.servlet;

import com.studentdevspace.dao.NotificationDAO;
import com.studentdevspace.dao.PostDAO;
import com.studentdevspace.dao.UserDAO;
import com.studentdevspace.dao.VoteDAO;
import com.studentdevspace.model.Post;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.SQLException;

@WebServlet("/vote")
public class VoteServlet extends HttpServlet {

    private VoteDAO voteDAO;
    private PostDAO postDAO;
    private NotificationDAO notificationDAO;
    private UserDAO userDAO;

    @Override
    public void init() {
        voteDAO = new VoteDAO();
        postDAO = new PostDAO();
        notificationDAO = new NotificationDAO();
        userDAO = new UserDAO();
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        User currentUser = (User) session.getAttribute("currentUser");

        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String postIdStr = request.getParameter("postId");
        String valueStr = request.getParameter("value");

        if (postIdStr == null || valueStr == null) {
            out.print("{\"success\": false, \"message\": \"Missing parameters\"}");
            return;
        }

        try {
            int postId = Integer.parseInt(postIdStr);
            int value = Integer.parseInt(valueStr);

            int newCount = voteDAO.votePost(currentUser.getId(), postId, value);

            if (value > 0) {
                Post post = postDAO.getPostById(postId, null);
                if (post != null && post.getUserId() != currentUser.getId()) {
                    userDAO.adjustReputation(post.getUserId(), 1);
                    notificationDAO.addNotification(
                        post.getUserId(),
                        currentUser.getId(),
                        postId,
                        currentUser.getFullName() + " upvoted your post: " + post.getTitle(),
                        "UPVOTE"
                    );
                }
            }

            out.print("{\"success\": true, \"newVoteCount\": " + newCount + "}");
        } catch (SQLException e) {
            e.printStackTrace();
            out.print("{\"success\": false, \"message\": \"" + e.getMessage() + "\"}");
        }
    }
}
