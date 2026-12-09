<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Create Post | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="max-width: 860px; margin: 0 auto; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 2.2rem;">
            <h1 style="font-size: 1.65rem; margin-bottom: 0.4rem;">
                <i class="fas fa-edit" style="color: var(--accent);"></i> Create Discussion or Doubt Thread
            </h1>
            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 1.5rem;">
                Broadcast your tech question or insight to Kristu Jayanti College peers
            </p>

            <c:if test="${not empty errorMessage}">
                <div style="background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid #ef4444; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem;">
                    ${errorMessage}
                </div>
            </c:if>

            <form action="${pageContext.request.contextPath}/create-post" method="POST">
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 1.25rem;">
                    <div>
                        <label style="display: block; margin-bottom: 0.4rem; color: var(--text-secondary); font-size: 0.88rem;">Thread Format</label>
                        <select name="type" class="form-control" required>
                            <option value="DOUBT">❓ Ask a Coding Doubt</option>
                            <option value="TECH_TALK">📢 Share a Tech Talk / Insight</option>
                        </select>
                    </div>

                    <div>
                        <label style="display: block; margin-bottom: 0.4rem; color: var(--text-secondary); font-size: 0.88rem;">Academic Category</label>
                        <select name="category" class="form-control" required>
                            <option value="Java & Servlets">Java & Servlets (Unit 1 & 4)</option>
                            <option value="Web Scripting">Web Scripting / HTML5 / JS (Unit 3)</option>
                            <option value="Python & AI">Python & AI</option>
                            <option value="Data Structures">Data Structures & Algorithms</option>
                            <option value="Database & SQL">Database & SQL / JDBC</option>
                            <option value="General Tech">General Tech Discussion</option>
                        </select>
                    </div>
                </div>

                <div class="form-group">
                    <label for="title">Title / Problem Summary</label>
                    <input type="text" id="title" name="title" class="form-control" placeholder="e.g. How to prevent ClassCastException in Generic DAO?" required>
                </div>

                <div class="form-group">
                    <label for="content">Detailed Explanation</label>
                    <textarea id="content" name="content" class="form-control" rows="7" placeholder="Explain the problem or topic in detail. What did you expect vs what actually happened?" required></textarea>
                </div>

                <div class="form-group">
                    <label for="codeSnippet">Code Snippet (Optional)</label>
                    <textarea id="codeSnippet" name="codeSnippet" class="form-control" rows="6" placeholder="// Paste relevant Java, HTML, JS, or SQL snippet here..."></textarea>
                </div>

                <div class="form-group">
                    <label for="codeLanguage">Code Language Syntax</label>
                    <select id="codeLanguage" name="codeLanguage" class="form-control">
                        <option value="java">Java</option>
                        <option value="javascript">JavaScript / HTML</option>
                        <option value="sql">SQL (MySQL)</option>
                        <option value="python">Python</option>
                        <option value="cpp">C / C++</option>
                        <option value="plaintext">Plain Text</option>
                    </select>
                </div>

                <div style="display: flex; gap: 1rem; justify-content: flex-end; margin-top: 1.5rem;">
                    <a href="${pageContext.request.contextPath}/feed" class="btn btn-outline">Cancel</a>
                    <button type="submit" class="btn btn-accent"><i class="fas fa-paper-plane"></i> Publish Thread</button>
                </div>
            </form>
        </div>
    </main>

    <jsp:include page="/includes/footer.jsp" />
</body>
</html>
