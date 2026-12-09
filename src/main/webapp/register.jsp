<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Register | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div class="auth-card" style="max-width: 580px;">
            <div class="auth-header">
                <span class="brand-badge"><i class="fas fa-id-badge"></i> Kristu Jayanti College</span>
                <h2>Join Student Dev Space</h2>
                <p style="color: var(--text-secondary); font-size: 0.9rem; margin-top: 0.3rem;">
                    Exclusively restricted to verified KJC students & faculty
                </p>
            </div>

            <c:if test="${not empty errorMessage}">
                <div style="background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid #ef4444; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem; font-size: 0.9rem; text-align: center;">
                    <i class="fas fa-exclamation-triangle"></i> ${errorMessage}
                </div>
            </c:if>

            <form id="registerForm" action="${pageContext.request.contextPath}/register" method="POST">
                <div class="form-group">
                    <label for="fullName">Full Name</label>
                    <input type="text" id="fullName" name="fullName" class="form-control" placeholder="Alex Thomas" required>
                </div>

                <div class="form-group">
                    <label for="email">College Email Address (@kjc.edu.in)</label>
                    <input type="email" id="email" name="email" class="form-control" placeholder="alex.thomas@kjc.edu.in" required>
                </div>

                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div class="form-group">
                        <label for="regNumber">Register No.</label>
                        <input type="text" id="regNumber" name="regNumber" class="form-control" placeholder="23BCA01" required>
                    </div>

                    <div class="form-group">
                        <label for="batchYear">Batch / Passing Year</label>
                        <input type="number" id="batchYear" name="batchYear" class="form-control" value="2026" required>
                    </div>
                </div>

                <div class="form-group">
                    <label for="department">Department</label>
                    <select id="department" name="department" class="form-control">
                        <option value="Computer Science (BCA)">Computer Science (BCA)</option>
                        <option value="Computer Science (B.Sc CS)">Computer Science (B.Sc CS)</option>
                        <option value="Computer Applications (MCA)">Computer Applications (MCA)</option>
                        <option value="Data Science (M.Sc)">Data Science (M.Sc)</option>
                        <option value="Artificial Intelligence (B.Sc AI)">Artificial Intelligence (B.Sc AI)</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="bio">Student Bio / Tech Focus</label>
                    <input type="text" id="bio" name="bio" class="form-control" placeholder="e.g. Java Servlets, Algorithms, Full-Stack Web Development">
                </div>

                <div class="form-group">
                    <label for="password">Password</label>
                    <input type="password" id="password" name="password" class="form-control" placeholder="••••••••" required>
                </div>

                <button type="submit" class="btn btn-accent" style="width: 100%; justify-content: center; padding: 0.8rem; font-size: 1rem; margin-top: 0.5rem;">
                    <i class="fas fa-user-plus"></i> Complete Registration
                </button>
            </form>

            <div style="text-align: center; margin-top: 1.5rem; font-size: 0.9rem; color: var(--text-secondary);">
                Already registered? <a href="${pageContext.request.contextPath}/login">Login to your account</a>
            </div>
        </div>
    </main>

    <jsp:include page="/includes/footer.jsp" />
    <script>const contextPath = "${pageContext.request.contextPath}";</script>
    <script src="${pageContext.request.contextPath}/js/app.js"></script>
</body>
</html>
