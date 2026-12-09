<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Saved Bookmarks | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="margin-bottom: 1.5rem;">
            <h1 style="font-size: 1.8rem; font-weight: 800;">
                <i class="fas fa-bookmark" style="color: var(--accent);"></i> Saved Doubts & Tech Talks
            </h1>
            <p style="color: var(--text-secondary); font-size: 0.95rem;">
                Your curated personal library of bookmarked technical discussions and solutions
            </p>
        </div>

        <c:choose>
            <c:when test="${not empty savedPosts}">
                <c:forEach var="post" items="${savedPosts}">
                    <div class="post-card">
                        <div class="post-body">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div style="display: flex; gap: 0.5rem; align-items: center; font-size: 0.82rem;">
                                    <c:choose>
                                        <c:when test="${post.type == 'DOUBT'}">
                                            <span class="badge badge-doubt">Doubt</span>
                                        </c:when>
                                        <c:otherwise>
                                            <span class="badge badge-talk">Tech Talk</span>
                                        </c:otherwise>
                                    </c:choose>

                                    <c:if test="${post.resolved}">
                                        <span class="badge badge-resolved">Solved</span>
                                    </c:if>
                                    <span style="color: var(--text-secondary); margin-left: 0.3rem;">in ${post.category}</span>
                                </div>

                                <button class="bookmark-btn" data-post-id="${post.id}" 
                                        style="background: transparent; border: none; color: var(--accent); cursor: pointer; font-size: 1.1rem;" 
                                        title="Remove Bookmark">
                                    <i class="fas fa-bookmark"></i>
                                </button>
                            </div>

                            <a href="${pageContext.request.contextPath}/post?id=${post.id}" class="post-title">
                                ${post.title}
                            </a>

                            <div class="post-meta">
                                <span><i class="fas fa-user-circle"></i> ${post.authorName} (${post.authorRegNo})</span>
                                <span><i class="fas fa-clock"></i> ${post.createdAt}</span>
                                <span><i class="fas fa-comments"></i> ${post.commentCount} Answers</span>
                                <span><i class="fas fa-thumbs-up"></i> ${post.voteCount} Votes</span>
                            </div>
                        </div>
                    </div>
                </c:forEach>
            </c:when>
            <c:otherwise>
                <div style="text-align: center; background: var(--bg-card); border: 1px solid var(--border); padding: 3.5rem; border-radius: 12px;">
                    <i class="fas fa-bookmark" style="font-size: 3rem; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <h3>No Bookmarked Posts Yet</h3>
                    <p style="color: var(--text-secondary); margin-top: 0.5rem;">
                        Click the bookmark icon on any discussion or doubt in the community feed to save it here for offline revision!
                    </p>
                    <a href="${pageContext.request.contextPath}/feed" class="btn btn-accent" style="margin-top: 1.2rem;">
                        <i class="fas fa-compass"></i> Explore Community
                    </a>
                </div>
            </c:otherwise>
        </c:choose>
    </main>

    <jsp:include page="/includes/footer.jsp" />
    <script>const contextPath = "${pageContext.request.contextPath}";</script>
    <script src="${pageContext.request.contextPath}/js/app.js"></script>
</body>
</html>
