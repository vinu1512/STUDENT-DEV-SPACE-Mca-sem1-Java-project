<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core" %>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Live Code Sandbox | KJC Student Dev Space</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="${pageContext.request.contextPath}/css/styles.css">
    <style>
        .sandbox-layout {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
            margin-top: 1rem;
        }
        @media (max-width: 900px) {
            .sandbox-layout {
                grid-template-columns: 1fr;
            }
        }
        .editor-pane {
            width: 100%;
            height: 480px;
            background: #050811;
            color: #38bdf8;
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 1rem;
            font-family: 'Fira Code', 'Consolas', monospace;
            font-size: 0.92rem;
            line-height: 1.5;
            resize: vertical;
            outline: none;
        }
        .editor-pane:focus {
            border-color: var(--accent);
            box-shadow: 0 0 0 2px var(--accent-glow);
        }
        .preview-pane {
            width: 100%;
            height: 480px;
            background: #ffffff;
            border: 1px solid var(--border);
            border-radius: 8px;
        }
    </style>
</head>
<body>

    <jsp:include page="/includes/navbar.jsp" />

    <main class="main-content">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
            <div>
                <h1 style="font-size: 1.8rem; font-weight: 800;">
                    <i class="fas fa-terminal" style="color: var(--accent);"></i> KJC Interactive Code Sandbox
                </h1>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    Experiment with HTML5, CSS3, JavaScript (ES6) snippets right inside your browser before sharing on Dev Space
                </p>
            </div>

            <div style="display: flex; gap: 0.75rem;">
                <button id="runBtn" class="btn btn-accent"><i class="fas fa-play"></i> Run Code</button>
                <button id="templateBtn" class="btn btn-outline"><i class="fas fa-magic"></i> Load Template</button>
                <button id="clearBtn" class="btn btn-outline"><i class="fas fa-trash"></i> Clear</button>
            </div>
        </div>

        <div class="sandbox-layout">
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
                    <label style="color: var(--text-secondary); font-size: 0.88rem; font-weight: 600;">
                        <i class="fas fa-file-code"></i> HTML5 / CSS3 / JavaScript (ES6)
                    </label>
                    <span style="font-size: 0.78rem; color: var(--text-muted);">Real-time Execution</span>
                </div>
                <textarea id="sourceCode" class="editor-pane" spellcheck="false"></textarea>
            </div>

            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
                    <label style="color: var(--text-secondary); font-size: 0.88rem; font-weight: 600;">
                        <i class="fas fa-window-maximize"></i> Live Browser Output
                    </label>
                    <span style="font-size: 0.78rem; color: var(--success);"><i class="fas fa-circle"></i> Active Sandbox</span>
                </div>
                <iframe id="previewFrame" class="preview-pane"></iframe>
            </div>
        </div>
    </main>

    <jsp:include page="/includes/footer.jsp" />

    <script>
        const defaultCode = `<!DOCTYPE html>
<html>
<head>
  <style>
    body {
      background: #090d16;
      color: #f8fafc;
      font-family: 'Inter', sans-serif;
      text-align: center;
      padding: 40px 20px;
    }
    .card {
      background: #162032;
      border: 1px solid #38bdf8;
      border-radius: 12px;
      padding: 30px;
      max-width: 480px;
      margin: 0 auto;
      box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    }
    h2 { color: #38bdf8; margin-top: 0; }
    p { color: #94a3b8; font-size: 15px; }
    .badge {
      background: #0284c7;
      color: white;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 12px;
    }
    button {
      background: #38bdf8;
      color: #090d16;
      border: none;
      padding: 10px 20px;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      margin-top: 15px;
    }
    button:hover { background: #7dd3fc; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">KJC CS SANDBOX</span>
    <h2>Hello Jayantians! 👋</h2>
    <p>This code is executing live inside your browser sandbox.</p>
    <button onclick="greet()">Click for Alert</button>
  </div>

  <script>
    function greet() {
      alert("Greetings from Kristu Jayanti College Student Dev Space!");
    }
  <\/script>
</body>
</html>`;

        const textarea = document.getElementById('sourceCode');
        const iframe = document.getElementById('previewFrame');

        textarea.value = defaultCode;

        function run() {
            const code = textarea.value;
            const doc = iframe.contentDocument || iframe.contentWindow.document;
            doc.open();
            doc.write(code);
            doc.close();
        }

        document.getElementById('runBtn').addEventListener('click', run);
        document.getElementById('templateBtn').addEventListener('click', () => {
            textarea.value = defaultCode;
            run();
        });
        document.getElementById('clearBtn').addEventListener('click', () => {
            textarea.value = '';
            run();
        });

        // Run initially
        run();
    </script>
</body>
</html>
