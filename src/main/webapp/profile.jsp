<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>${profileUser.fullName} | Student Profile</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <!-- Profile Banner -->
        <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 2rem; margin-bottom: 2rem; display: flex; gap: 2rem; align-items: center; flex-wrap: wrap;">
            <div style="background: linear-gradient(135deg, #0284c7, #38bdf8); color: #090d16; width: 85px; height: 85px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2.5rem; font-weight: 800; box-shadow: 0 0 20px rgba(56, 189, 248, 0.3);">
                ${profileUser.fullName.substring(0, 1).toUpperCase()}
            </div>

            <div style="flex: 1;">
                <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 0.3rem; flex-wrap: wrap;">
                    <h1 style="font-size: 1.85rem; font-weight: 800;">${profileUser.fullName}</h1>
                    <span class="badge badge-role">${profileUser.role}</span>
                    <span class="brand-badge">${profileUser.department}</span>
                </div>

                <p style="color: var(--text-secondary); font-size: 0.92rem;">
                    <i class="fas fa-university"></i> Kristu Jayanti College &bull; Reg: <strong>${profileUser.regNumber}</strong> &bull; Batch: <strong>${profileUser.batchYear}</strong>
                </p>
                <p style="color: var(--text-secondary); font-size: 0.88rem; margin-top: 0.2rem;">
                    <i class="fas fa-envelope"></i> ${profileUser.email} &bull; Joined: ${profileUser.createdAt}
                </p>
                <p style="color: var(--accent); font-size: 0.92rem; margin-top: 0.5rem; font-style: italic;">
                    "${profileUser.bio}"
                </p>
            </div>

            <!-- Reputation & Post Counter -->
            <div style="display: flex; gap: 1rem;">
                <div style="background: var(--bg-primary); border: 1px solid var(--border); padding: 1rem 1.4rem; border-radius: 10px; text-align: center;">
                    <div style="font-size: 1.6rem; font-weight: 800; color: var(--accent);">${profileUser.reputationScore}</div>
                    <div style="font-size: 0.78rem; color: var(--text-secondary); text-transform: uppercase;">Reputation Points</div>
                </div>
                <div style="background: var(--bg-primary); border: 1px solid var(--border); padding: 1rem 1.4rem; border-radius: 10px; text-align: center;">
                    <div style="font-size: 1.6rem; font-weight: 800; color: var(--success);">${userPosts.size()}</div>
                    <div style="font-size: 0.78rem; color: var(--text-secondary); text-transform: uppercase;">Threads Created</div>
                </div>
            </div>
        </div>

        <c:if test="${param.updated == 'true'}">
            <div style="background: rgba(34, 197, 94, 0.15); color: #22c55e; border: 1px solid #22c55e; padding: 0.75rem; border-radius: 8px; margin-bottom: 1.5rem; text-align: center;">
                <i class="fas fa-check-circle"></i> Profile details updated successfully!
            </div>
        </c:if>

        <!-- Edit Profile Form for Own Profile -->
        <c:if test="${isOwnProfile}">
            <div style="background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 1.5rem; margin-bottom: 2rem;">
                <h3 style="font-size: 1.15rem; margin-bottom: 1rem;">
                    <i class="fas fa-user-edit"></i> Edit Your Student Profile
                </h3>
                <form action="${pageContext.request.contextPath}/profile" method="POST">
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem;">
                        <div class="form-group">
                            <label>Full Name</label>
                            <input type="text" name="fullName" value="${profileUser.fullName}" class="form-control" required>
                        </div>
                        <div class="form-group">
                            <label>Department</label>
                            <input type="text" name="department" value="${profileUser.department}" class="form-control" required>
                        </div>
                        <div class="form-group">
                            <label>Batch Year</label>
                            <input type="number" name="batchYear" value="${profileUser.batchYear}" class="form-control" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label>Bio & Tech Interests</label>
                        <input type="text" name="bio" value="${profileUser.bio}" class="form-control" placeholder="e.g. Java, Cloud Computing, Full-Stack Development">
                    </div>
                    <button type="submit" class="btn btn-accent" style="padding: 0.5rem 1.2rem;">
                        <i class="fas fa-save"></i> Save Profile Changes
                    </button>
                </form>
            </div>
        </c:if>

        <!-- User Posts -->
        <h2 style="font-size: 1.35rem; margin-bottom: 1rem;">
            <i class="fas fa-stream"></i> Student Posts & Doubts (${userPosts.size()})
        </h2>

        <c:choose>
            <c:when test="${not empty userPosts}">
                <c:forEach var="post" items="${userPosts}">
                    <div class="post-card">
                        <div class="post-body">
                            <div style="display: flex; gap: 0.5rem; align-items: center; font-size: 0.82rem; margin-bottom: 0.3rem;">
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

                            <a href="${pageContext.request.contextPath}/post?id=${post.id}" class="post-title">
                                ${post.title}
                            </a>

                            <div class="post-meta">
                                <span><i class="fas fa-clock"></i> ${post.createdAt}</span>
                                <span><i class="fas fa-comments"></i> ${post.commentCount} Answers</span>
                                <span><i class="fas fa-thumbs-up"></i> ${post.voteCount} Votes</span>
                            </div>
                        </div>
                    </div>
                </c:forEach>
            </c:when>
            <c:otherwise>
                <div style="text-align: center; background: var(--bg-card); border: 1px solid var(--border); padding: 3rem; border-radius: 12px; color: var(--text-secondary);">
                    No threads created by this student yet.
                </div>
            </c:otherwise>
        </c:choose>
    </main>

    <jsp:include page="/includes/footer.jsp" />
</body>
</html>
