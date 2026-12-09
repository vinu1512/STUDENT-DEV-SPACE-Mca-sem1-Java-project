<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>${post.title} | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <a href="${pageContext.request.contextPath}/feed" style="display: inline-flex; align-items: center; gap: 0.4rem; margin-bottom: 1.2rem; color: var(--text-secondary); font-size: 0.9rem;">
            <i class="fas fa-arrow-left"></i> Back to Community Feed
        </a>

        <!-- Main Post Card -->
        <div class="post-card" style="flex-direction: column;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; flex-wrap: wrap;">
                <div>
                    <div style="display: flex; gap: 0.5rem; align-items: center; font-size: 0.82rem; margin-bottom: 0.5rem;">
                        <c:choose>
                            <c:when test="${post.type == 'DOUBT'}">
                                <span class="badge badge-doubt"><i class="fas fa-question-circle"></i> Doubt</span>
                            </c:when>
                            <c:otherwise>
                                <span class="badge badge-talk"><i class="fas fa-bullhorn"></i> Tech Talk</span>
                            </c:otherwise>
                        </c:choose>

                        <c:if test="${post.resolved}">
                            <span class="badge badge-resolved"><i class="fas fa-check-circle"></i> Solved</span>
                        </c:if>

                        <span style="color: var(--text-secondary); margin-left: 0.3rem;">Category: <strong>${post.category}</strong></span>
                    </div>

                    <h1 style="font-size: 1.8rem; margin: 0.4rem 0;">${post.title}</h1>

                    <div class="post-meta">
                        <span>
                            <i class="fas fa-user-circle"></i> 
                            Posted by <a href="${pageContext.request.contextPath}/profile?id=${post.userId}" style="color: var(--text-primary); font-weight: 600;">${post.authorName}</a> (${post.authorRegNo})
                        </span>
                        <span><i class="fas fa-clock"></i> ${post.createdAt}</span>
                        <span><i class="fas fa-eye"></i> ${post.viewCount} Views</span>
                    </div>
                </div>

                <!-- Author Actions -->
                <div style="display: flex; gap: 0.6rem;">
                    <button class="bookmark-btn btn btn-outline" data-post-id="${post.id}" style="padding: 0.45rem 0.8rem; font-size: 0.85rem;">
                        <i class="${post.bookmarkedByCurrentUser ? 'fas' : 'far'} fa-bookmark"></i> Bookmark
                    </button>
                    <c:if test="${sessionScope.currentUser.id == post.userId && post.type == 'DOUBT'}">
                        <form action="${pageContext.request.contextPath}/post/resolve" method="POST">
                            <input type="hidden" name="postId" value="${post.id}">
                            <input type="hidden" name="resolved" value="${!post.resolved}">
                            <button type="submit" class="btn ${post.resolved ? 'btn-outline' : 'btn-accent'}" style="padding: 0.45rem 0.8rem; font-size: 0.85rem;">
                                <i class="fas ${post.resolved ? 'fa-undo' : 'fa-check'}"></i> ${post.resolved ? 'Reopen Doubt' : 'Mark Resolved'}
                            </button>
                        </form>
                    </c:if>
                </div>
            </div>

            <hr style="border: 0; border-top: 1px solid var(--border); margin: 1.25rem 0;">

            <div style="font-size: 1.02rem; color: var(--text-primary); white-space: pre-wrap; line-height: 1.7;">
                ${post.content}
            </div>

            <c:if test="${not empty post.codeSnippet}">
                <div style="margin-top: 1.2rem;">
                    <div style="font-size: 0.82rem; color: var(--text-secondary); margin-bottom: 0.3rem;">
                        <i class="fas fa-code"></i> Attached Code (${post.codeLanguage})
                    </div>
                    <pre><code class="language-${post.codeLanguage}">${post.codeSnippet}</code></pre>
                </div>
            </c:if>

            <!-- Upvote Tally -->
            <div style="display: flex; align-items: center; gap: 0.8rem; margin-top: 1.5rem; background: var(--bg-primary); padding: 0.5rem 1rem; border-radius: 8px; width: fit-content; border: 1px solid var(--border);">
                <button class="vote-btn" data-post-id="${post.id}" data-value="1" title="Upvote"><i class="fas fa-chevron-up"></i></button>
                <span class="vote-count" id="vote-count-${post.id}" style="font-size: 1.05rem;">${post.voteCount}</span>
                <button class="vote-btn" data-post-id="${post.id}" data-value="-1" title="Downvote"><i class="fas fa-chevron-down"></i></button>
                <span style="color: var(--text-secondary); font-size: 0.85rem; margin-left: 0.4rem;">Jayantian Peer Votes</span>
            </div>
        </div>

        <!-- Answers Section -->
        <h2 style="font-size: 1.35rem; margin: 2rem 0 1rem 0;">
            <i class="fas fa-comments" style="color: var(--accent);"></i> Responses & Solutions (${comments.size()})
        </h2>

        <c:forEach var="comment" items="${comments}">
            <div style="background: var(--bg-card); border: 1px solid ${comment.accepted ? 'var(--success)' : 'var(--border)'}; border-radius: 10px; padding: 1.25rem 1.5rem; margin-bottom: 1rem;">
                <c:if test="${comment.accepted}">
                    <div style="color: var(--success); font-weight: bold; font-size: 0.84rem; margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.4rem;">
                        <i class="fas fa-check-circle"></i> ACCEPTED SOLUTION BY AUTHOR
                    </div>
                </c:if>

                <div style="font-size: 0.98rem; white-space: pre-wrap; line-height: 1.6;">${comment.content}</div>

                <c:if test="${not empty comment.codeSnippet}">
                    <pre><code class="language-${comment.codeLanguage}">${comment.codeSnippet}</code></pre>
                </c:if>

                <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 1rem; font-size: 0.84rem; color: var(--text-secondary); flex-wrap: wrap; gap: 0.5rem;">
                    <span>
                        Answered by <strong>${comment.authorName}</strong> (${comment.authorRegNo}) &bull; ${comment.createdAt}
                    </span>

                    <c:if test="${sessionScope.currentUser.id == post.userId && !comment.accepted}">
                        <form action="${pageContext.request.contextPath}/comment/accept" method="POST">
                            <input type="hidden" name="commentId" value="${comment.id}">
                            <input type="hidden" name="postId" value="${post.id}">
                            <button type="submit" class="btn" style="background: rgba(34, 197, 94, 0.15); color: var(--success); border: 1px solid var(--success); padding: 0.35rem 0.75rem; font-size: 0.82rem;">
                                <i class="fas fa-check"></i> Accept as Best Answer
                            </button>
                        </form>
                    </c:if>
                </div>
            </div>
        </c:forEach>

        <!-- Response Form -->
        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 1.5rem; margin-top: 2rem;">
            <h3 style="font-size: 1.15rem; margin-bottom: 1rem;">
                <i class="fas fa-reply"></i> Submit Your Answer / Contribution
            </h3>
            <form action="${pageContext.request.contextPath}/comment/add" method="POST">
                <input type="hidden" name="postId" value="${post.id}">
                <div class="form-group">
                    <label>Explanation / Answer Description</label>
                    <textarea name="content" class="form-control" rows="4" placeholder="Explain the fix or concept clearly for your fellow student..." required></textarea>
                </div>

                <div class="form-group">
                    <label>Code Snippet (Optional)</label>
                    <textarea name="codeSnippet" class="form-control" rows="3" placeholder="// Paste relevant Java / HTML / SQL snippet here..."></textarea>
                </div>

                <button type="submit" class="btn btn-accent">
                    <i class="fas fa-paper-plane"></i> Publish Response
                </button>
            </form>
        </div>

    </main>

    <jsp:include page="/includes/footer.jsp" />
    <script>const contextPath = "${pageContext.request.contextPath}";</script>
    <script src="${pageContext.request.contextPath}/js/app.js"></script>
</body>
</html>
