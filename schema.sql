-- ====================================================================
-- KJC STUDENT DEV SPACE - COMPLETE MULTI-PHASE DATABASE SCHEMA (MySQL)
-- College: Kristu Jayanti College (Autonomous), Bengaluru
-- System: Single-College Tech Talk & Coding Doubt Platform
-- Phases Covered: Phase 1, Phase 2, Phase 3, Phase 4
-- ====================================================================

CREATE DATABASE IF NOT EXISTS kjc_student_dev_space CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE kjc_student_dev_space;

-- --------------------------------------------------------------------
-- PHASE 1: CORE USERS & AUTHENTICATION
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    reg_number VARCHAR(30) NOT NULL UNIQUE,
    department VARCHAR(100) DEFAULT 'Computer Science',
    batch_year INT DEFAULT 2026,
    bio TEXT NULL,
    role ENUM('STUDENT', 'MODERATOR', 'FACULTY') DEFAULT 'STUDENT',
    reputation_score INT DEFAULT 10,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_email (email),
    INDEX idx_user_reg (reg_number)
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 1 & PHASE 3: CATEGORIES & TAGS
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255) NULL,
    icon_class VARCHAR(50) DEFAULT 'fa-code'
) ENGINE=InnoDB;

INSERT INTO categories (name, description, icon_class) VALUES
('Java & Servlets', 'Core OOP, Collections, Multithreading, Jakarta Servlets & JSP', 'fa-coffee'),
('Web Scripting', 'HTML5, CSS3, JavaScript ES6, AJAX & REST APIs', 'fa-globe'),
('Python & AI', 'Python scripting, ML, Data Science & algorithms', 'fa-python'),
('Data Structures', 'Arrays, Linked Lists, Trees, Graphs, Sorting & Searching', 'fa-project-diagram'),
('Database & SQL', 'MySQL, PostgreSQL, JDBC, transactions & indexing', 'fa-database'),
('General Tech', 'Dev tools, Git, Linux, Career & Hackathons', 'fa-laptop-code')
ON DUPLICATE KEY UPDATE name=name;

-- --------------------------------------------------------------------
-- PHASE 1: POSTS (TECH TALKS & CODING DOUBTS)
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL DEFAULT 1,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    code_snippet MEDIUMTEXT NULL,
    code_language VARCHAR(30) DEFAULT 'plaintext',
    type ENUM('DOUBT', 'TECH_TALK') NOT NULL DEFAULT 'DOUBT',
    category VARCHAR(50) DEFAULT 'Java & Servlets',
    is_resolved BOOLEAN DEFAULT FALSE,
    view_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_post_type (type),
    INDEX idx_post_created (created_at)
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 1: COMMENTS & ANSWERS
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS comments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id INT NOT NULL,
    user_id INT NOT NULL,
    content TEXT NOT NULL,
    code_snippet MEDIUMTEXT NULL,
    code_language VARCHAR(30) DEFAULT 'plaintext',
    is_accepted BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_comment_post (post_id)
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 1: VOTES (+1 Upvote / -1 Downvote)
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS votes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    post_id INT DEFAULT NULL,
    comment_id INT DEFAULT NULL,
    vote_value TINYINT NOT NULL, -- +1 for upvote, -1 for downvote
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_post_vote (user_id, post_id),
    UNIQUE KEY unique_user_comment_vote (user_id, comment_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
    FOREIGN KEY (comment_id) REFERENCES comments(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 2: BOOKMARKS (SAVED DOUBTS & TALKS)
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS bookmarks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    post_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_bookmark (user_id, post_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 2: NOTIFICATIONS
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    sender_id INT DEFAULT NULL,
    post_id INT DEFAULT NULL,
    message VARCHAR(255) NOT NULL,
    type VARCHAR(30) DEFAULT 'INFO',
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE SET NULL,
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
    INDEX idx_notif_user_unread (user_id, is_read)
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 4: CODE REPOSITORY / SNIPPET SHOWCASE
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS code_snippets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT NULL,
    language VARCHAR(30) NOT NULL DEFAULT 'javascript',
    code_content MEDIUMTEXT NOT NULL,
    tags VARCHAR(255) DEFAULT 'utils,algorithm',
    is_public BOOLEAN DEFAULT TRUE,
    fork_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- PHASE 4: AUDIT LOGS & PLATFORM ANALYTICS
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS activity_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    action VARCHAR(100) NOT NULL,
    details VARCHAR(255) NULL,
    ip_address VARCHAR(45) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- --------------------------------------------------------------------
-- SEED DATA FOR KJC DEV SPACE
-- Default test password for sample accounts: password123 (BCrypt hash)
-- --------------------------------------------------------------------
INSERT INTO users (full_name, email, password_hash, reg_number, department, batch_year, bio, role, reputation_score)
VALUES 
('Alex Thomas', 'alex.thomas@kjc.edu.in', '$2a$10$X8a3wK3YjXz.R1qC4w7gqubH7R0Fh1q5wG.7Z4cT4K3c1y9pQ8a.a', '23BCA01', 'BCA', 2026, 'Full-stack Java & cloud enthusiast at Kristu Jayanti College.', 'STUDENT', 45),
('Priya Sharma', 'priya.s@kjc.edu.in', '$2a$10$X8a3wK3YjXz.R1qC4w7gqubH7R0Fh1q5wG.7Z4cT4K3c1y9pQ8a.a', '23BScCS05', 'B.Sc Computer Science', 2026, 'Algorithms & Competitive Programming lead. Passionate about Java Collections.', 'MODERATOR', 90),
('Dr. Augustine KJC', 'faculty.cs@kjc.edu.in', '$2a$10$X8a3wK3YjXz.R1qC4w7gqubH7R0Fh1q5wG.7Z4cT4K3c1y9pQ8a.a', 'FAC001', 'Computer Science & Applications', 2020, 'Faculty Mentor - Web Technologies & Advanced Java.', 'FACULTY', 250)
ON DUPLICATE KEY UPDATE full_name=full_name;

INSERT INTO posts (user_id, category_id, title, content, code_snippet, code_language, type, category, is_resolved, view_count)
VALUES 
(1, 1, 'NullPointerException when invoking RequestDispatcher.forward() in Servlet', 
'Hello Jayantians, I am working on my Unit 4 Servlet lab. Whenever I try to forward the request to a protected JSP page after authentication, I get a NullPointerException on the RequestDispatcher line.\n\nCould someone explain why getRequestDispatcher might return null or how path prefixing works in Tomcat?',
'String destination = "/dashboard.jsp";\nRequestDispatcher dispatcher = request.getRequestDispatcher(destination);\nif (dispatcher != null) {\n    dispatcher.forward(request, response);\n} else {\n    System.err.println("Dispatcher returned null!");\n}',
'java', 'DOUBT', 'Java & Servlets', FALSE, 24),

(2, 2, 'Deep Dive: Why ES6 fetch() + AJAX beats full-page form reloads in Servlet apps', 
'A quick tech talk for Jayantians building web projects! In traditional servlet programming, submitting a form reloads the whole page. By using fetch() with application/x-www-form-urlencoded or JSON, you can update upvote tallies, post comments, and toggle bookmarks asynchronously without losing scroll position.\n\nHere is a clean pattern we can use across all our JSP servlets.',
'fetch(contextPath + "/vote", {\n    method: "POST",\n    headers: { "Content-Type": "application/x-www-form-urlencoded" },\n    body: `postId=${postId}&value=1`\n})\n.then(res => res.json())\n.then(data => {\n    if (data.success) {\n        document.getElementById(`votes-${postId}`).innerText = data.newVoteCount;\n    }\n});',
'javascript', 'TECH_TALK', 'Web Scripting', TRUE, 78)
ON DUPLICATE KEY UPDATE title=title;

INSERT INTO comments (post_id, user_id, content, code_snippet, code_language, is_accepted)
VALUES 
(1, 2, 
'Make sure the path starts with a leading slash `/` if you want it resolved relative to the web application root context! If you use `dashboard.jsp` without the leading slash, it looks relative to the current servlet path mapping.',
'// Correct form:\nRequestDispatcher rd = request.getRequestDispatcher("/dashboard.jsp");\nrd.forward(request, response);',
'java', TRUE);

INSERT INTO code_snippets (user_id, title, description, language, code_content, tags)
VALUES
(1, 'Fast Binary Search in Java with Recursion', 'Clean recursive implementation of binary search algorithm with edge-case handling.', 'java',
'public class BinarySearch {\n    public static int search(int[] arr, int target, int low, int high) {\n        if (low > high) return -1;\n        int mid = low + (high - low) / 2;\n        if (arr[mid] == target) return mid;\n        if (arr[mid] > target) return search(arr, target, low, mid - 1);\n        return search(arr, target, mid + 1, high);\n    }\n}',
'dsa,java,algorithms,recursion');
