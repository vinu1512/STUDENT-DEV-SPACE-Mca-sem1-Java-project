<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Share Snippet | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="max-width: 800px; margin: 0 auto; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 2rem;">
            <h1 style="font-size: 1.65rem; margin-bottom: 0.4rem;">
                <i class="fas fa-code-branch" style="color: var(--accent);"></i> Publish a Reusable Snippet
            </h1>
            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 1.5rem;">
                Contribute an algorithm or utility function to the Kristu Jayanti campus code bank
            </p>

            <c:if test="${not empty errorMessage}">
                <div style="background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid #ef4444; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem;">
                    ${errorMessage}
                </div>
            </c:if>

            <form action="${pageContext.request.contextPath}/snippets" method="POST">
                <div class="form-group">
                    <label>Snippet Title</label>
                    <input type="text" name="title" class="form-control" placeholder="e.g. Depth First Search in Java" required>
                </div>

                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div class="form-group">
                        <label>Programming Language</label>
                        <select name="language" class="form-control" required>
                            <option value="java">Java</option>
                            <option value="javascript">JavaScript / ES6</option>
                            <option value="python">Python</option>
                            <option value="sql">SQL / MySQL</option>
                            <option value="cpp">C / C++</option>
                        </select>
                    </div>

                    <div class="form-group">
                        <label>Tags (Comma separated)</label>
                        <input type="text" name="tags" class="form-control" placeholder="dsa, graph, search, recursion">
                    </div>
                </div>

                <div class="form-group">
                    <label>Description / Usage Notes</label>
                    <input type="text" name="description" class="form-control" placeholder="Short description of what this function achieves...">
                </div>

                <div class="form-group">
                    <label>Code Content</label>
                    <textarea name="codeContent" class="form-control" rows="10" placeholder="// Paste your working function or class code here..." required></textarea>
                </div>

                <div style="display: flex; gap: 1rem; justify-content: flex-end; margin-top: 1.5rem;">
                    <a href="${pageContext.request.contextPath}/snippets" class="btn btn-outline">Cancel</a>
                    <button type="submit" class="btn btn-accent"><i class="fas fa-upload"></i> Share to Campus Bank</button>
                </div>
            </form>
        </div>
    </main>

    <jsp:include page="/includes/footer.jsp" />
</body>
</html>
