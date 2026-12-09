package com.studentdevspace.servlet;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;

@WebFilter("/*")
public class AuthFilter implements Filter {

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest req = (HttpServletRequest) request;
        HttpServletResponse res = (HttpServletResponse) response;
        String uri = req.getRequestURI();

        // Allow public static assets and authentication endpoints
        boolean isPublic = uri.endsWith("/login") || 
                           uri.endsWith("/register") || 
                           uri.endsWith("/login.jsp") || 
                           uri.endsWith("/register.jsp") || 
                           uri.contains("/css/") || 
                           uri.contains("/js/") || 
                           uri.contains("/images/") ||
                           uri.endsWith("/favicon.ico");

        HttpSession session = req.getSession(false);
        boolean loggedIn = (session != null && session.getAttribute("currentUser") != null);

        if (loggedIn || isPublic) {
            chain.doFilter(request, response);
        } else {
            res.sendRedirect(req.getContextPath() + "/login");
        }
    }
}
