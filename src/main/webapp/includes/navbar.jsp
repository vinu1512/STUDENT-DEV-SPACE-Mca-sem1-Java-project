<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<nav class="kjc-navbar">
    <div class="nav-container">
        <a href="${pageContext.request.contextPath}/feed" class="nav-brand">
            <span class="brand-badge">KJC</span> Student Dev Space
        </a>

        <c:if test="${not empty sessionScope.currentUser}">
            <div class="nav-search">
                <form action="${pageContext.request.contextPath}/feed" method="GET">
                    <input type="text" name="q" placeholder="Search doubts, tech talks, code..." value="${param.q != null ? param.q : ''}">
                    <button type="submit"><i class="fas fa-search"></i></button>
                </form>
            </div>

            <div class="nav-links">
                <a href="${pageContext.request.contextPath}/feed" class="nav-item">
                    <i class="fas fa-stream"></i> Community
                </a>
                <a href="${pageContext.request.contextPath}/sandbox" class="nav-item" title="Live Web Sandbox">
                    <i class="fas fa-terminal"></i> Sandbox
                </a>
                <a href="${pageContext.request.contextPath}/snippets" class="nav-item" title="Code Repository">
                    <i class="fas fa-code-branch"></i> Snippets
                </a>
                <a href="${pageContext.request.contextPath}/bookmarks" class="nav-item" title="Saved Doubts">
                    <i class="fas fa-bookmark"></i> Saved
                </a>
                <a href="${pageContext.request.contextPath}/notifications" class="nav-item" title="Notifications">
                    <i class="fas fa-bell"></i> Alerts
                    <c:if test="${sessionScope.unreadNotificationCount > 0}">
                        <span class="notification-pill">${sessionScope.unreadNotificationCount}</span>
                    </c:if>
                </a>
                <a href="${pageContext.request.contextPath}/create-post" class="btn btn-accent">
                    <i class="fas fa-plus-circle"></i> Ask / Share
                </a>
                <div class="user-profile-menu">
                    <a href="${pageContext.request.contextPath}/profile" style="display: flex; align-items: center; gap: 0.5rem; color: var(--text-primary); text-decoration: none;">
                        <span class="user-avatar">${sessionScope.currentUser.fullName.substring(0, 1).toUpperCase()}</span>
                        <span style="font-size: 0.9rem; font-weight: 600;">${sessionScope.currentUser.fullName}</span>
                    </a>
                    <a href="${pageContext.request.contextPath}/logout" title="Logout" style="color: var(--text-secondary); margin-left: 0.4rem;">
                        <i class="fas fa-sign-out-alt"></i>
                    </a>
                </div>
            </div>
        </c:if>
    </div>
</nav>
