<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Snippet Repository | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; flex-wrap: wrap; gap: 1rem;">
            <div>
                <h1 style="font-size: 1.8rem; font-weight: 800;">
                    <i class="fas fa-code-branch" style="color: var(--accent);"></i> Code Snippet Repository
                </h1>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    Reusable utility functions, algorithm templates, and boilerplates shared by Jayantians
                </p>
            </div>

            <a href="${pageContext.request.contextPath}/snippet/create" class="btn btn-accent">
                <i class="fas fa-plus"></i> Share a Snippet
            </a>
        </div>

        <!-- Search Bar -->
        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 10px; padding: 0.85rem 1.25rem; margin-bottom: 1.5rem;">
            <form action="${pageContext.request.contextPath}/snippets" method="GET" style="display: flex; gap: 0.75rem;">
                <input type="text" name="q" class="form-control" placeholder="Search by title, description or tag (e.g. dsa, recursion, sql)..." value="${searchQuery}" style="flex: 1;">
                <button type="submit" class="btn btn-accent"><i class="fas fa-search"></i> Search</button>
            </form>
        </div>

        <!-- Snippet Cards -->
        <c:choose>
            <c:when test="${not empty snippets}">
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 1.25rem;">
                    <c:forEach var="s" items="${snippets}">
                        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 1.3rem; display: flex; flex-direction: column;">
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
                                <span class="brand-badge" style="font-size: 0.75rem; text-transform: uppercase;">${s.language}</span>
                                <span style="font-size: 0.8rem; color: var(--text-secondary);"><i class="fas fa-user"></i> ${s.authorName}</span>
                            </div>

                            <h3 style="font-size: 1.15rem; margin: 0.4rem 0; color: var(--text-primary);">${s.title}</h3>
                            <p style="color: var(--text-secondary); font-size: 0.88rem; margin-bottom: 0.6rem;">${s.description}</p>

                            <pre style="max-height: 180px; overflow-y: auto; font-size: 0.82rem; margin-top: auto;"><code>${s.codeContent}</code></pre>

                            <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.8rem; font-size: 0.8rem; color: var(--text-muted);">
                                <span><i class="fas fa-tags"></i> ${s.tags}</span>
                                <span>${s.createdAt}</span>
                            </div>
                        </div>
                    </c:forEach>
                </div>
            </c:when>
            <c:otherwise>
                <div style="text-align: center; background: var(--bg-card); border: 1px solid var(--border); padding: 3.5rem; border-radius: 12px;">
                    <i class="fas fa-code" style="font-size: 3rem; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <h3>No Snippets Found</h3>
                    <p style="color: var(--text-secondary); margin-top: 0.5rem;">Be the first student to publish a reusable algorithm or helper function!</p>
                </div>
            </c:otherwise>
        </c:choose>
    </main>

    <jsp:include page="/includes/footer.jsp" />
</body>
</html>
