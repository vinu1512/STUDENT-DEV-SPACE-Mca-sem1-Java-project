<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Login | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div class="auth-card">
            <div class="auth-header">
                <span class="brand-badge"><i class="fas fa-university"></i> KJC Jayantian Portal</span>
                <h2>Student Dev Space</h2>
                <p style="color: var(--text-secondary); font-size: 0.9rem; margin-top: 0.3rem;">
                    Sign in with your Kristu Jayanti College student account
                </p>
            </div>

            <c:if test="${not empty errorMessage}">
                <div style="background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid #ef4444; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem; font-size: 0.9rem; text-align: center;">
                    <i class="fas fa-exclamation-triangle"></i> ${errorMessage}
                </div>
            </c:if>

            <c:if test="${param.msg == 'logged_out'}">
                <div style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid #38bdf8; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem; font-size: 0.9rem; text-align: center;">
                    <i class="fas fa-info-circle"></i> You have logged out successfully.
                </div>
            </c:if>

            <form action="${pageContext.request.contextPath}/login" method="POST">
                <div class="form-group">
                    <label for="email"><i class="fas fa-envelope"></i> KJC College Email</label>
                    <input type="email" id="email" name="email" class="form-control" placeholder="alex.thomas@kjc.edu.in" required>
                </div>

                <div class="form-group">
                    <label for="password"><i class="fas fa-lock"></i> Password</label>
                    <input type="password" id="password" name="password" class="form-control" placeholder="••••••••" required>
                </div>

                <button type="submit" class="btn btn-accent" style="width: 100%; justify-content: center; padding: 0.8rem; font-size: 1rem; margin-top: 0.5rem;">
                    <i class="fas fa-sign-in-alt"></i> Login to Dev Space
                </button>
            </form>

            <div style="text-align: center; margin-top: 1.5rem; font-size: 0.9rem; color: var(--text-secondary);">
                New Jayantian student? <a href="${pageContext.request.contextPath}/register">Create an account</a>
            </div>

            <div style="margin-top: 1.5rem; padding-top: 1rem; border-top: 1px solid var(--border); font-size: 0.8rem; color: var(--text-muted); text-align: center;">
                Demo Credentials: <code>alex.thomas@kjc.edu.in</code> | Password: <code>password</code>
            </div>
        </div>
    </main>

    <jsp:include page="/includes/footer.jsp" />

</body>
</html>
