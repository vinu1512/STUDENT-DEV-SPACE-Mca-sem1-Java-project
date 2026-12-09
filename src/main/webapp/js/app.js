/* ====================================================================
   KJC STUDENT DEV SPACE - CLIENT SCRIPTING & AJAX HANDLERS
   ==================================================================== */

document.addEventListener("DOMContentLoaded", function () {
    // 1. Upvote AJAX Handler
    document.querySelectorAll(".vote-btn").forEach(button => {
        button.addEventListener("click", function (e) {
            e.preventDefault();
            const postId = this.getAttribute("data-post-id");
            const value = this.getAttribute("data-value");
            const voteCountEl = document.getElementById("vote-count-" + postId);

            if (!postId) return;

            fetch(contextPath + "/vote", {
                method: "POST",
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                body: "postId=" + encodeURIComponent(postId) + "&value=" + encodeURIComponent(value)
            })
            .then(res => res.json())
            .then(data => {
                if (data.success && voteCountEl) {
                    voteCountEl.textContent = data.newVoteCount;
                } else if (data.message) {
                    alert(data.message);
                }
            })
            .catch(err => console.error("Error casting vote:", err));
        });
    });

    // 2. Bookmark AJAX Toggle Handler
    document.querySelectorAll(".bookmark-btn").forEach(button => {
        button.addEventListener("click", function (e) {
            e.preventDefault();
            const postId = this.getAttribute("data-post-id");
            if (!postId) return;

            const icon = this.querySelector("i");

            fetch(contextPath + "/bookmark", {
                method: "POST",
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                body: "postId=" + encodeURIComponent(postId)
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    if (data.isBookmarked) {
                        this.style.color = "#38bdf8";
                        if (icon) {
                            icon.classList.remove("far");
                            icon.classList.add("fas");
                        }
                    } else {
                        this.style.color = "#94a3b8";
                        if (icon) {
                            icon.classList.remove("fas");
                            icon.classList.add("far");
                        }
                    }
                }
            })
            .catch(err => console.error("Error toggling bookmark:", err));
        });
    });

    // 3. Client-Side College Email Validation
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", function (e) {
            const email = document.getElementById("email").value.trim().toLowerCase();
            if (!email.endsWith("@kjc.edu.in") && !email.endsWith("@kristujayanti.com")) {
                alert("Restricted Access: Registration is only open to Kristu Jayanti College students (@kjc.edu.in or @kristujayanti.com)!");
                e.preventDefault();
            }
        });
    }
});
