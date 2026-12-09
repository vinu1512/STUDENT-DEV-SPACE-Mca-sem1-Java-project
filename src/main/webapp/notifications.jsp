<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Notifications | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800;">
                <i class="fas fa-bell" style="color: var(--accent);"></i> Activity & Alert Center
            </h1>
            <p style="color: var(--text-secondary); font-size: 0.95rem;">
                Stay updated with upvotes, responses, and solution marks on your doubts and talks
            </p>
        </div>

        <c:choose>
            <c:when test="${not empty notifications}">
                <c:forEach var="n" items="${notifications}">
                    <div style="background: var(--bg-card); border: 1px solid var(--border); border-left: 4px solid var(--accent); border-radius: 10px; padding: 1.1rem 1.4rem; margin-bottom: 0.85rem; display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;">
                        <div>
                            <div style="font-size: 0.96rem; color: var(--text-primary); font-weight: 500;">
                                <c:choose>
                                    <c:when test="${n.type == 'SOLUTION'}"><i class="fas fa-check-circle" style="color: var(--success); margin-right: 0.3rem;"></i></c:when>
                                    <c:when test="${n.type == 'UPVOTE'}"><i class="fas fa-arrow-circle-up" style="color: var(--accent); margin-right: 0.3rem;"></i></c:when>
                                    <c:otherwise><i class="fas fa-comment-dots" style="color: var(--warning); margin-right: 0.3rem;"></i></c:otherwise>
                                </c:choose>
                                ${n.message}
                            </div>
                            <div style="font-size: 0.8rem; color: var(--text-secondary); margin-top: 0.3rem;">
                                <i class="fas fa-clock"></i> ${n.createdAt}
                            </div>
                        </div>

                        <c:if test="${n.postId != null}">
                            <a href="${pageContext.request.contextPath}/post?id=${n.postId}" class="btn btn-outline" style="padding: 0.35rem 0.85rem; font-size: 0.82rem;">
                                <i class="fas fa-external-link-alt"></i> View Post
                            </a>
                        </c:if>
                    </div>
                </c:forEach>
            </c:when>
            <c:otherwise>
                <div style="text-align: center; background: var(--bg-card); border: 1px solid var(--border); padding: 3.5rem; border-radius: 12px;">
                    <i class="fas fa-bell-slash" style="font-size: 3rem; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <h3>All Caught Up!</h3>
                    <p style="color: var(--text-secondary); margin-top: 0.5rem;">
                        No pending alerts. Whenever someone interacts with your posts, you will see notifications here.
                    </p>
                </div>
            </c:otherwise>
        </c:choose>
    </main>

    <jsp:include page="/includes/footer.jsp" />
</body>
</html>
