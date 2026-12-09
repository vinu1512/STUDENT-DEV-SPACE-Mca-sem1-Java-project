package com.studentdevspace.servlet;

import com.studentdevspace.dao.SnippetDAO;
import com.studentdevspace.model.CodeSnippet;
import com.studentdevspace.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;

import java.io.IOException;
import java.sql.SQLException;
import java.util.List;

@WebServlet({"/snippets", "/snippet/create"})
public class SnippetServlet extends HttpServlet {

    private SnippetDAO snippetDAO;

    @Override
    public void init() {
        snippetDAO = new SnippetDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String path = request.getServletPath();

        if ("/snippet/create".equals(path)) {
            request.getRequestDispatcher("/create-snippet.jsp").forward(request, response);
            return;
        }

        String search = request.getParameter("q");
        try {
            List<CodeSnippet> snippets = snippetDAO.getAllPublicSnippets(search);
            request.setAttribute("snippets", snippets);
            request.setAttribute("searchQuery", search != null ? search : "");
            request.getRequestDispatcher("/snippets.jsp").forward(request, response);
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

        String title = request.getParameter("title");
        String description = request.getParameter("description");
        String language = request.getParameter("language");
        String codeContent = request.getParameter("codeContent");
        String tags = request.getParameter("tags");

        CodeSnippet snippet = new CodeSnippet();
        snippet.setUserId(currentUser.getId());
        snippet.setTitle(title != null ? title.trim() : "Untitled Snippet");
        snippet.setDescription(description != null ? description.trim() : "");
        snippet.setLanguage(language != null ? language : "javascript");
        snippet.setCodeContent(codeContent != null ? codeContent.trim() : "");
        snippet.setTags(tags != null ? tags.trim() : "general");
        snippet.setPublic(true);

        try {
            snippetDAO.createSnippet(snippet);
            response.sendRedirect(request.getContextPath() + "/snippets");
        } catch (SQLException e) {
            e.printStackTrace();
            request.setAttribute("errorMessage", "Failed to save snippet: " + e.getMessage());
            request.getRequestDispatcher("/create-snippet.jsp").forward(request, response);
        }
    }
}
