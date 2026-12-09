<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Community Feed | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <!-- Header Banner & Action Bar -->
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; flex-wrap: wrap; gap: 1rem;">
            <div>
                <h1 style="font-size: 1.85rem; font-weight: 800;">
                    <i class="fas fa-terminal" style="color: var(--accent);"></i> KJC Student Dev Space
                </h1>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    Kristu Jayanti College single-university tech talk & coding doubts exchange platform
                </p>
            </div>
            <div style="display: flex; gap: 0.8rem;">
                <a href="${pageContext.request.contextPath}/sandbox" class="btn btn-outline">
                    <i class="fas fa-play"></i> Code Sandbox
                </a>
                <a href="${pageContext.request.contextPath}/create-post" class="btn btn-accent">
                    <i class="fas fa-plus-circle"></i> Ask Doubt / Share Talk
                </a>
            </div>
        </div>

        <!-- Community Resolution Stats Banner (Phases 3 & 4) -->
        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 1.1rem 1.5rem; margin-bottom: 1.5rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; text-align: center;">
            <div style="border-right: 1px solid var(--border);">
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--accent);">${posts.size()}</div>
                <div style="font-size: 0.82rem; color: var(--text-secondary); text-transform: uppercase;">Active Feed Threads</div>
            </div>
            <div style="border-right: 1px solid var(--border);">
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--warning);">${totalDoubts}</div>
                <div style="font-size: 0.82rem; color: var(--text-secondary); text-transform: uppercase;">Coding Doubts Asked</div>
            </div>
            <div style="border-right: 1px solid var(--border);">
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--success);">${resolvedDoubts}</div>
                <div style="font-size: 0.82rem; color: var(--text-secondary); text-transform: uppercase;">Doubts Resolved</div>
            </div>
            <div>
                <div style="font-size: 1.5rem; font-weight: 800; color: var(--purple);">KJC CS</div>
                <div style="font-size: 0.82rem; color: var(--text-secondary); text-transform: uppercase;">Campus Moderated</div>
            </div>
        </div>

        <!-- Filter & Search Controls -->
        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 10px; padding: 0.85rem 1.25rem; margin-bottom: 1.5rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
            <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
                <a href="${pageContext.request.contextPath}/feed?type=ALL&category=${selectedCategory}" class="btn ${selectedType == 'ALL' ? 'btn-accent' : 'btn-outline'}">
                    All Streams
                </a>
                <a href="${pageContext.request.contextPath}/feed?type=DOUBT&category=${selectedCategory}" class="btn ${selectedType == 'DOUBT' ? 'btn-accent' : 'btn-outline'}">
                    <i class="fas fa-question-circle"></i> Coding Doubts
                </a>
                <a href="${pageContext.request.contextPath}/feed?type=TECH_TALK&category=${selectedCategory}" class="btn ${selectedType == 'TECH_TALK' ? 'btn-accent' : 'btn-outline'}">
                    <i class="fas fa-comments"></i> Tech Talks
                </a>
            </div>

            <div style="display: flex; align-items: center; gap: 0.6rem; font-size: 0.88rem; color: var(--text-secondary);">
                <span>Domain:</span>
                <select onchange="location = this.value;" style="background: var(--bg-input); color: var(--text-primary); border: 1px solid var(--border); padding: 0.45rem 0.75rem; border-radius: 6px; outline: none;">
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=ALL" ${selectedCategory == 'ALL' ? 'selected' : ''}>All Categories</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=Java%20%26%20Servlets" ${selectedCategory == 'Java & Servlets' ? 'selected' : ''}>Java & Servlets (Unit 4)</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=Web%20Scripting" ${selectedCategory == 'Web Scripting' ? 'selected' : ''}>Web Scripting (Unit 3)</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=Python%20%26%20AI" ${selectedCategory == 'Python & AI' ? 'selected' : ''}>Python & AI</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=Data%20Structures" ${selectedCategory == 'Data Structures' ? 'selected' : ''}>Data Structures & Algorithms</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=Database%20%26%20SQL" ${selectedCategory == 'Database & SQL' ? 'selected' : ''}>Database & SQL</option>
                    <option value="${pageContext.request.contextPath}/feed?type=${selectedType}&category=General%20Tech" ${selectedCategory == 'General Tech' ? 'selected' : ''}>General Tech</option>
                </select>
            </div>
        </div>

        <!-- Post Cards List -->
        <c:choose>
            <c:when test="${not empty posts}">
                <c:forEach var="post" items="${posts}">
                    <div class="post-card">
                        <!-- Upvote Column -->
                        <div class="vote-box">
                            <button class="vote-btn" data-post-id="${post.id}" data-value="1" title="Upvote"><i class="fas fa-chevron-up"></i></button>
                            <span class="vote-count" id="vote-count-${post.id}">${post.voteCount}</span>
                            <button class="vote-btn" data-post-id="${post.id}" data-value="-1" title="Downvote"><i class="fas fa-chevron-down"></i></button>
                        </div>

                        <!-- Post Body -->
                        <div class="post-body">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div style="display: flex; gap: 0.5rem; align-items: center; font-size: 0.82rem;">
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

                                    <span style="color: var(--text-secondary); margin-left: 0.3rem;">in <strong>${post.category}</strong></span>
                                </div>

                                <!-- Bookmark Button -->
                                <button class="bookmark-btn" data-post-id="${post.id}" 
                                        style="background: transparent; border: none; color: ${post.bookmarkedByCurrentUser ? 'var(--accent)' : 'var(--text-secondary)'}; cursor: pointer; font-size: 1.1rem;" 
                                        title="${post.bookmarkedByCurrentUser ? 'Saved in Bookmarks' : 'Save to Bookmarks'}">
                                    <i class="${post.bookmarkedByCurrentUser ? 'fas' : 'far'} fa-bookmark"></i>
                                </button>
                            </div>

                            <a href="${pageContext.request.contextPath}/post?id=${post.id}" class="post-title">
                                ${post.title}
                            </a>

                            <p style="color: var(--text-secondary); font-size: 0.94rem; max-height: 3.6em; overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;">
                                ${post.content}
                            </p>

                            <c:if test="${not empty post.codeSnippet}">
                                <pre style="max-height: 80px; overflow: hidden; font-size: 0.8rem; margin: 0.5rem 0;"><code>${post.codeSnippet}</code></pre>
                            </c:if>

                            <div class="post-meta">
                                <span>
                                    <i class="fas fa-user-circle"></i> 
                                    <a href="${pageContext.request.contextPath}/profile?id=${post.userId}" style="color: var(--text-primary); font-weight: 600;">
                                        ${post.authorName}
                                    </a> 
                                    (${post.authorRegNo})
                                </span>
                                <span><i class="fas fa-clock"></i> ${post.createdAt}</span>
                                <span><i class="fas fa-comments"></i> ${post.commentCount} Answers</span>
                                <span><i class="fas fa-eye"></i> ${post.viewCount} Views</span>
                            </div>
                        </div>
                    </div>
                </c:forEach>
            </c:when>
            <c:otherwise>
                <div style="text-align: center; background: var(--bg-card); border: 1px solid var(--border); padding: 3.5rem; border-radius: 12px;">
                    <i class="fas fa-inbox" style="font-size: 3rem; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <h3>No Discussions Found</h3>
                    <p style="color: var(--text-secondary); margin-top: 0.5rem;">
                        Be the first student to raise a doubt or initiate a tech discussion for fellow Jayantians!
                    </p>
                    <a href="${pageContext.request.contextPath}/create-post" class="btn btn-accent" style="margin-top: 1.2rem;">
                        <i class="fas fa-plus"></i> Post a Thread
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
