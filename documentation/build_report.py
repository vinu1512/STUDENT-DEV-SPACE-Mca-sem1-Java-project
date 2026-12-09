# -*- coding: utf-8 -*-
"""Build the Student Dev Space Project-Based Practical Report."""
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn, nsdecls
from docx.shared import Cm, Inches, Pt, RGBColor, Twips
from docx.enum.section import WD_ORIENT
from create_dfd import create_dfd

ROOT = Path(r"D:\Sem1 projects\Java - Student Dev Space")
TEMPLATE = ROOT / "documentation" / "Java - Project based Learning Documentation format.docx"
OUTPUT = ROOT / "Java Student Dev Space Project Report.docx"
SCREENSHOT_DIR = ROOT / "screenshots of the output"
DFD_OUTPUT = ROOT / "Student Dev Space DFD.png"

PROJECT = "Student Dev Space"
REG = "26MCAD47"
NAME = "Vinu R."
COURSE = "MCA-D"
GUIDE = "Dr. N. Kohila"
_indent_next_paragraph = False


def set_run_font(run, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color


def shade_cell(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_cell_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "8")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        tcBorders.append(el)
    tcPr.append(tcBorders)


def cell_text(cell, text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.LEFT, color=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(2)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, color=color)
    set_cell_border(cell)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    set_run_font(run, size=11)


def set_keep_with_next(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    kwn = OxmlElement("w:keepNext")
    pPr.append(kwn)


def setup_headers(doc):
    section = doc.sections[0]
    section.different_first_page_header_footer = True
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.header_distance = Cm(0.8)
    section.footer_distance = Cm(0.6)

    first_header = section.first_page_header
    first_header.is_linked_to_previous = False
    for p in first_header.paragraphs:
        p.text = ""
    first_footer = section.first_page_footer
    first_footer.is_linked_to_previous = False
    for p in first_footer.paragraphs:
        p.text = ""

    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.clear()
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r1 = hp.add_run(PROJECT)
    set_run_font(r1, size=11, italic=True)
    tab_stops = hp.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
    r2 = hp.add_run("\t" + REG)
    set_run_font(r2, size=11, italic=True)
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "000000")
    pBdr.append(bottom)
    hp._p.get_or_add_pPr().append(pBdr)

    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.clear()
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_number(fp)


def replace_paragraph_text(paragraph, text, size=16, bold=None, italic=None, align=None):
    if align is not None:
        paragraph.alignment = align
    if not paragraph.runs:
        run = paragraph.add_run(text)
        set_run_font(run, size=size, bold=bool(bold), italic=bool(italic))
        return
    first = paragraph.runs[0]
    first.text = text
    if bold is not None:
        first.bold = bold
    if italic is not None:
        first.italic = italic
    first.font.size = Pt(size)
    first.font.name = "Times New Roman"
    for extra in paragraph.runs[1:]:
        extra.text = ""


def body_para(doc, text, size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, first_line=False):
    global _indent_next_paragraph
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(0)
    pf.line_spacing = 1.5
    if _indent_next_paragraph or first_line:
        pf.first_line_indent = Inches(0.5)
        _indent_next_paragraph = False
    run = p.add_run(text)
    set_run_font(run, size=12, bold=bold, italic=italic)
    return p


def heading(doc, text, size=16):
    global _indent_next_paragraph
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(14)
    pf.space_after = Pt(8)
    pf.keep_with_next = True
    pf.page_break_before = True
    pf.line_spacing = 1.5
    run = p.add_run(text)
    set_run_font(run, size=16, bold=True)
    _indent_next_paragraph = True
    return p


def subhead(doc, text):
    global _indent_next_paragraph
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(14)
    pf.space_after = Pt(8)
    pf.keep_with_next = True
    pf.line_spacing = 1.5
    run = p.add_run(text)
    set_run_font(run, size=14, bold=True)
    _indent_next_paragraph = True
    return p


def bullet(doc, text, level=0):
    global _indent_next_paragraph
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Inches(0.35 + 0.25 * level)
    pf.first_line_indent = Inches(-0.2)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.5
    if _indent_next_paragraph:
        pf.left_indent += Inches(0.5)
        _indent_next_paragraph = False
    run = p.add_run("•  " + text)
    set_run_font(run, size=12)
    return p


def code_block(doc, title, code):
    if title:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(title)
        set_run_font(r, size=11, bold=True, italic=True)
    paragraphs = []
    for line in code.strip("\n").split("\n"):
        p = doc.add_paragraph()
        paragraphs.append(p)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.space_after = Pt(0)
        pf.space_before = Pt(0)
        pf.line_spacing = 1.0
        pf.left_indent = Inches(0.15)
        run = p.add_run(line)
        set_run_font(run, name="Consolas", size=8.5)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "F3F4F6")
        pPr.append(shd)
    paragraphs[-1].paragraph_format.space_after = Pt(10)
    return paragraphs[0]


def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    for i, h in enumerate(headers):
        cell_text(table.rows[0].cells[i], h, bold=True, size=10, align=WD_ALIGN_PARAGRAPH.CENTER, color=RGBColor(255, 255, 255))
        shade_cell(table.rows[0].cells[i], "1F4E79")
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            cell_text(table.rows[r_i + 1].cells[c_i], val, size=10)
            if r_i % 2 == 1:
                shade_cell(table.rows[r_i + 1].cells[c_i], "D6E3F0")
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph()
    return table


def page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break()  # page break via special
    # Use actual page break
    last = p.runs[0]._element
    br = last.find(qn("w:br"))
    # Better:
    p2 = doc.add_paragraph()
    run = p2.add_run()
    run.add_break()


from docx.enum.text import WD_BREAK


def add_page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def add_screenshot(doc, figure_number, caption, image_path):
    image_paragraph = doc.add_paragraph()
    image_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_paragraph.paragraph_format.space_after = Pt(2)
    image_paragraph.paragraph_format.keep_with_next = True
    image_paragraph.add_run().add_picture(str(image_path), width=Inches(6.25))

    caption_paragraph = doc.add_paragraph()
    caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_paragraph.paragraph_format.space_before = Pt(2)
    caption_paragraph.paragraph_format.space_after = Pt(12)
    caption_paragraph.paragraph_format.keep_together = True
    run = caption_paragraph.add_run(f"Figure 8.{figure_number}: {caption}")
    set_run_font(run, size=10)


def add_dfd(doc, image_path):
    image_paragraph = doc.add_paragraph()
    image_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_paragraph.paragraph_format.space_before = Pt(4)
    image_paragraph.paragraph_format.space_after = Pt(2)
    image_paragraph.paragraph_format.keep_with_next = True
    image_paragraph.add_run().add_picture(str(image_path), width=Inches(6.25))

    caption_paragraph = doc.add_paragraph()
    caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_paragraph.paragraph_format.space_after = Pt(8)
    caption_paragraph.paragraph_format.keep_together = True
    run = caption_paragraph.add_run(
        "Figure 6.1: Level 1 data flow diagram for Student Dev Space."
    )
    set_run_font(run, size=10)


def fill_cover(doc):
    paras = doc.paragraphs
    if len(paras) > 1 and not paras[1].text.strip():
        paras[1].clear()
    replace_paragraph_text(paras[2], "Project-based Practical Report on", size=16, bold=True)
    replace_paragraph_text(
        paras[3],
        "“Student Dev Space”",
        size=20,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )
    replace_paragraph_text(
        paras[6],
        "Submitted in partial fulfilment of the requirements for “Java and Web Programming” for the 1st Semester",
        size=16,
        bold=False,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )
    replace_paragraph_text(
        paras[9],
        "Master of Computer Applications (MCA) – MCA-D",
        size=16,
        bold=False,
    )
    replace_paragraph_text(paras[13], "Submitted by", size=16, align=WD_ALIGN_PARAGRAPH.CENTER)
    replace_paragraph_text(
        paras[15],
        f"                {NAME}\t{REG}",
        size=16,
        bold=True,
        italic=True,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    )
    replace_paragraph_text(paras[20], " \t\t\t\tUnder the guidance of", size=16)
    replace_paragraph_text(paras[21], GUIDE, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    # Contents heading stays; replace list items with sample-style numbered TOC
    toc = [
        (23, "Contents"),
        (24, ""),
        (25, "1. Title of the Project"),
        (26, "2. Introduction"),
        (27, "3. Objective of the Project"),
        (28, "4. Scope of the Project"),
        (29, "5. Software Specifications"),
        (30, "6. Workflow of the Project"),
        (31, "7. Modules of the Project – Phase-wise explanation of design and execution of Modules"),
        (32, "8. Source Code (Only functional code structure)"),
        (33, "9. Features of the Project"),
        (34, "10. Future Enhancements"),
        (35, "11. Conclusion"),
    ]
    for idx, text in toc:
        bold = idx == 23
        replace_paragraph_text(paras[idx], text, size=16, bold=bold)

    # College footer lines after guide
    extra = doc.paragraphs[22]
    replace_paragraph_text(
        extra,
        "Kristu Jayanti (Deemed to be University), K. Narayanapura, Kothanur, Bengaluru  |  Academic Year 2026–2027",
        size=12,
        italic=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )


def add_toc_table(doc):
    heading(doc, "TABLE OF CONTENTS")
    rows = [
        ["1", "Title of the Project", "4"],
        ["2", "Introduction", "5"],
        ["3", "Objective of the Project", "8"],
        ["4", "Scope of the Project", "10"],
        ["5", "Software Specifications", "12"],
        ["6", "Workflow of the Project", "15"],
        ["7", "Modules of the Project", "18"],
        ["7.1", "Phase 1: Core Application Setup and Design", "18"],
        ["7.2", "Phase 2: Structured Programming and Reliability", "18"],
        ["7.3", "Phase 3: Web Interface and Client Interaction", "19"],
        ["7.4", "Phase 4: Server-Side Integration and Execution", "20"],
        ["8", "Source Code", "21"],
        ["9", "Features of the Project", "31"],
        ["10", "Future Enhancements", "33"],
        ["11", "Conclusion", "35"],
    ]
    add_table(doc, ["SL. No", "Content", "Page Number"], rows, [1.1, 4.6, 1.3])
    body_para(
        doc,
        "Note: Page numbers follow the printed layout of this Word document. After opening the file in Microsoft Word, update fields if required so that header and footer page numbers refresh.",
        italic=True,
        first_line=False,
        size=11,
    )


def write_body(doc):
    heading(doc, "1. TITLE OF THE PROJECT")
    body_para(
        doc,
        "Student Dev Space (KJC Student Dev Space) — a single-college tech-talk and coding-doubt web platform for Kristu Jayanti College, implemented as a Java web application using Jakarta Servlets, JSP, JDBC, and MySQL.",
        first_line=False,
    )
    body_para(
        doc,
        "The complete project title used in source metadata (pom.xml) is “KJC Student Dev Space”. The Maven artifact is student-dev-space, packaged as a WAR with finalName student-dev-space. The application is a campus-scoped community for coding doubts, tech talks, votes, comments, bookmarks, notifications, profiles, a public snippet repository, and a browser-side HTML/CSS/JavaScript sandbox.",
    )
    body_para(
        doc,
        "This report is submitted in partial fulfilment of the requirements of Java and Web Programming, First Semester, Master of Computer Applications (MCA), section MCA-D, Academic Year 2026–2027. The candidate is Vinu R., Register Number 26MCAD47, working under the guidance of Dr. N. Kohila.",
    )
    body_para(
        doc,
        "The title is operational as well as academic. “Student” identifies the primary user community: undergraduate and postgraduate learners of computing programmes at Kristu Jayanti College. “Dev Space” identifies the purpose: a shared workspace in which a doubt, a code fragment, a vote, or a published snippet becomes a persistent campus record rather than a private chat message. The system is intentionally single-university. Registration is restricted to college email domains @kjc.edu.in and @kristujayanti.com, which is enforced both in Java (UserDAO.isValidKJCEmail) and in the registration form script.",
    )

    heading(doc, "2. INTRODUCTION")
    subhead(doc, "Campus Coding Practice and the Need for a Web System")
    body_para(
        doc,
        "Students of Java, web technologies, data structures, and databases repeatedly meet the same class of problems: a NullPointerException on RequestDispatcher, confusion about leading slashes in servlet paths, uncertainty about JDBC parameter binding, or a question about ES6 fetch() versus a full page reload. In a typical classroom these questions travel through informal channels—WhatsApp groups, corridor conversations, or a one-to-one message to a faculty member. Those channels do not keep a searchable archive, do not attach a runnable snippet to the question, and do not let peers vote an answer into visibility.",
    )
    body_para(
        doc,
        "A college-scoped web application can keep those artefacts in one place. Student Dev Space stores users, posts, comments, votes, bookmarks, notifications, and public code snippets in a MySQL database named kjc_student_dev_space. The browser never talks to the database. It sends HTTP requests to Jakarta servlets running in Apache Tomcat 10+. Each servlet coordinates with DAO classes that use PreparedStatement objects. JSP pages render the result, and selected actions (vote, bookmark) return JSON so the page can update without a full reload.",
    )
    body_para(
        doc,
        "The implementation is bounded. It is a practical project demonstrating a Java web application and a community workflow. It is not a public Stack Overflow clone, not a multi-tenant SaaS product, and not an identity-provider integration with the college ERP. Claims in this report are grounded in the source tree under src/main/java, the JSP views under src/main/webapp, the Maven descriptor pom.xml, the deployment descriptor web.xml, and the schema script schema.sql. Where a capability is absent from those artefacts, it is stated as a limitation or as a future enhancement.",
    )

    subhead(doc, "Operational Problem and Project Rationale")
    body_para(
        doc,
        "The project addresses four related needs. Students need a place to publish a coding doubt or a short tech talk with an optional code block and a language tag. Peers need a way to answer, upvote, bookmark, and mark a comment as the accepted solution. Faculty and moderators need the same workspace, distinguished by role values STUDENT, MODERATOR, and FACULTY stored on the users table. The platform also needs lightweight awareness: unread notification counts in the session, a profile page with reputation, and a snippet gallery that is independent of a single discussion thread.",
    )
    body_para(
        doc,
        "The educational rationale is equally important. The repository is organised so that a first-semester MCA student can follow a request from a JSP form, through a @WebServlet mapping, into a DAO, and back to a view. Phase 1 establishes domain models, JDBC connectivity, and authentication with BCrypt. Phase 2 adds bookmarks, notifications, and accepted-answer transactions. Phase 3 adds AJAX vote and bookmark handlers, feed filters, and JSTL views. Phase 4 adds the snippet repository, activity-oriented tables, feed statistics, and the live HTML sandbox.",
    )
    body_para(
        doc,
        "Unlike a console JDBC assignment, this system must keep session state. AuthFilter intercepts every URI, allows public login and static assets, and redirects other requests to /login when currentUser is missing from the HttpSession. After a successful login, AuthServlet stores the User object and an unread notification count, then redirects to /feed. The session timeout in web.xml is 60 minutes, and the session cookie is marked HttpOnly.",
    )

    subhead(doc, "Stakeholders and Report Method")
    body_para(
        doc,
        "Students are the primary authors of doubts and tech talks. They register with a college email, register number, department, batch year, and optional bio. Moderators are expected to have higher reputation in the seed data and to participate as trusted peers. Faculty accounts exist in the role enumeration and in the seed row for a Computer Science mentor. A deployment operator installs JDK 17, Maven, Apache Tomcat 10+, and MySQL 8, runs schema.sql, and deploys student-dev-space.war.",
    )
    body_para(
        doc,
        "This report was prepared by examining the Java source tree, JSP and JavaScript files, CSS, web.xml, pom.xml, and schema.sql. Behaviour described here is the behaviour encoded in those files. No production deployment, load test, or formal accessibility audit is claimed. Demo credentials appear on login.jsp (alex.thomas@kjc.edu.in / password123) and corresponding BCrypt hashes are stored in schema.sql. Database credentials are constants in DBConnection.java (localhost, database kjc_student_dev_space, user root, password placeholder). Those defaults are suitable for a classroom machine and are not suitable as production secrets.",
    )
    body_para(
        doc,
        "The remainder of the report follows the prescribed documentation format: objectives, scope, software specifications, workflow, phase-wise modules, representative source, features, future work, and conclusion. Hardware and software tables follow the same two-column development-versus-recommended layout used in the department sample report. Source listings are functional extracts, not a reprint of every getter and every JSP tag.",
    )

    heading(doc, "3. OBJECTIVE OF THE PROJECT")
    subhead(doc, "Primary and Functional Objectives")
    body_para(
        doc,
        "The primary objective is to deliver a Java web application that supports a college-only community for coding doubts and tech talks, with durable storage in MySQL and request handling in Jakarta Servlets. A signed-in user should be able to authenticate, land on a filtered feed, publish or answer a post, and see the effect of votes and bookmarks without treating the browser as the system of record.",
    )
    body_para(doc, "Functional objectives implemented in the current repository include the following.")
    bullet(doc, "Student self-registration restricted to @kjc.edu.in and @kristujayanti.com, with BCrypt password hashing (cost factor 10) before INSERT into users.")
    bullet(doc, "Email-and-password login, session creation, unread-notification preload, and logout with session invalidation.")
    bullet(doc, "AuthFilter protection of application routes other than login, register, and static /css, /js, /images resources.")
    bullet(doc, "Creation of posts of type DOUBT or TECH_TALK, with title, narrative content, optional code snippet, language, and category.")
    bullet(doc, "Feed listing with type filter, category filter, and LIKE search across title, content, and code_snippet, plus vote counts, comment counts, and bookmark state.")
    bullet(doc, "Post detail with view-count increment, comment listing ordered by accepted flag then votes, and owner-driven resolve toggle.")
    bullet(doc, "AJAX POST /vote returning JSON {success, newVoteCount}, with reputation increment and UPVOTE notification to the author.")
    bullet(doc, "Comment add with +2 reputation; accepted-answer transaction that resets other comments, sets is_accepted, marks the post resolved, and notifies the owner.")
    bullet(doc, "Bookmark toggle via JSON and a /bookmarks page of saved posts.")
    bullet(doc, "Notification inbox with mark-all-read on view.")
    bullet(doc, "Profile view and self-edit of name, department, batch year, and bio.")
    bullet(doc, "Public snippet gallery with search, create-snippet form, and a client-side HTML/CSS/JavaScript sandbox.")

    subhead(doc, "Quality Objectives and Evidence")
    body_para(
        doc,
        "The project aims to demonstrate maintainability through package organisation: model, dao, servlet, and config. JavaBean-style models (User, Post, Comment, Bookmark, Notification, CodeSnippet) carry both persistence fields and join attributes such as authorName. DAO classes isolate SQL. Servlets are annotated with @WebServlet rather than listed individually in web.xml, which keeps the deployment descriptor small (welcome file, session-config) while still documenting timeout and cookie flags.",
    )
    body_para(
        doc,
        "Quality objectives include use of PreparedStatement for user-supplied values, BCrypt rather than clear-text passwords, unique keys on email and register number, and a transactional accept-answer path (conn.setAutoCommit(false), commit, rollback). Browser forms provide required attributes and a college-domain check; the server repeats the domain check in UserDAO. Session state is the signed-in User, not a hidden form field of user id for identity.",
    )
    body_para(
        doc,
        "This report does not claim that an acceptance test suite was executed. It defines behaviour that a reviewer can verify: successful and failed login, rejected non-college email, duplicate email or register number, feed filters, vote toggle-off, bookmark toggle, accepted answer resolving a doubt, snippet insert, and sandbox preview. Known gaps—connection pooling, CSRF tokens, output encoding, ownership checks on resolve, and hashed-but-still-embedded database passwords—are treated as improvement requirements rather than as evidence of production security.",
    )
    body_para(
        doc,
        "A further quality objective is traceability from assignment phases to packages. Phase 1 maps to User, Post, Comment, Vote models and DAOs plus AuthServlet. Phase 2 maps to BookmarkDAO, NotificationDAO, and CommentDAO.markAsAccepted. Phase 3 maps to feed.jsp, app.js fetch handlers, VoteServlet JSON, and JSTL iteration. Phase 4 maps to SnippetServlet, SandboxServlet, feed statistics, and the activity_logs table (defined in SQL even where servlet wiring is still thin). This mapping is the contract between the practical course and the repository.",
    )

    heading(doc, "4. SCOPE OF THE PROJECT")
    subhead(doc, "Included User and Community Functions")
    body_para(
        doc,
        "The application includes login, logout, college-email registration, and a protected application shell. The community feed displays thread cards with author name, register number, role, category, type, vote count, comment count, view count, and resolved state. Search covers post title, body, and attached code. Type can be restricted to DOUBT or TECH_TALK. Category values follow the seeded list: Java & Servlets, Web Scripting, Python & AI, Data Structures, Database & SQL, and General Tech.",
    )
    body_para(
        doc,
        "Discussion scope includes opening a post, incrementing views, listing comments, adding a comment with optional code, accepting one comment as the solution, and toggling is_resolved from the post page. Reputation is adjusted: +1 to the author on upvote by another user, +2 to a commenter, +5 on the accept path (currently awarded to the session user who accepts). Notifications of types UPVOTE, COMMENT, and SOLUTION are written to the notifications table and listed on /notifications.",
    )
    body_para(
        doc,
        "Persistence scope includes nine InnoDB tables: users, categories, posts, comments, votes, bookmarks, notifications, code_snippets, and activity_logs. Foreign keys cascade or set null according to schema.sql. Unique keys prevent duplicate email, register number, category name, double post-vote, double comment-vote, and duplicate bookmarks. The Maven WAR packages Jakarta Servlet 5.0 / JSP 3.0 APIs as provided, JSTL 2.0, MySQL Connector/J 8.3.0, jBCrypt 0.4, and Gson 2.10.1.",
    )

    subhead(doc, "Excluded Functions and Assumptions")
    body_para(
        doc,
        "The repository does not implement email verification, password reset, OAuth, LDAP, or college SSO. It does not send SMTP or SMS notifications; in-app rows are the only notification channel. It does not host a real server-side compiler or Judge0-style execution sandbox; sandbox.jsp previews HTML/CSS/JS in an iframe on the client. Fork_count exists on code_snippets but there is no fork servlet in the current tree. activity_logs is created in SQL; application writers for every user action are not fully wired in every servlet.",
    )
    body_para(
        doc,
        "There is no pagination on the main feed (all matching posts are grouped and ordered by created_at DESC). Snippet listing is limited to 50 rows. Notifications are limited to 50 rows. There is no dedicated admin console for banning users, editing another user’s role from the UI, or moderating posts. Role is stored and displayed; most write endpoints trust that a logged-in session may act, and PostServlet.toggleResolved does not verify that the caller owns the post.",
    )
    body_para(
        doc,
        "Operational assumptions include one college, one Tomcat instance, one MySQL schema on localhost:3306, and a small-to-medium campus community. DBConnection opens a DriverManager connection per call rather than a pool. The password in source is the literal string password, which must be aligned with the local MySQL root account. The schema contains seeded student, moderator, and faculty accounts for local demonstration.",
    )

    subhead(doc, "Constraints and Data Boundaries")
    body_para(
        doc,
        "DAO error handling frequently prints a stack trace and either returns false, null, or redirects to /feed. The browser user may therefore see a generic failure rather than a structured error identifier. JSON error paths in VoteServlet concatenate e.getMessage() into JSON without escaping, which is acceptable for classroom SQL messages but is not a robust API contract.",
    )
    body_para(
        doc,
        "Vote uniqueness is enforced per (user_id, post_id) and (user_id, comment_id). Comment vote totals are selected in CommentDAO, but the current VoteServlet only votes on posts. A second click on the same vote value deletes the row (toggle off). Reputation is not decremented when a vote is removed. Accepting an answer uses a transaction across three statements, which is the strongest integrity example in the project.",
    )
    body_para(
        doc,
        "JSP pages mix HTML, JSTL, and inline CSS. styles.css provides the campus dark-theme tokens. Client-side validation of college email is a convenience; UserDAO remains the authority. These constraints define the system as a teaching platform with a real request-response cycle, not as a hardened public forum.",
    )

    heading(doc, "5. SOFTWARE SPECIFICATIONS")
    subhead(doc, "Hardware Requirements Specification")
    add_table(
        doc,
        ["Hardware Component", "Minimum Development Specification", "Recommended Production Server Specification"],
        [
            ["Processor (CPU)", "Intel Core i3 / AMD Ryzen 3 (Dual Core 2.0 GHz)", "Intel Xeon E5 / AMD EPYC (Quad Core 3.2 GHz or higher)"],
            ["System Memory (RAM)", "4.0 GB DDR4 RAM", "16.0 GB ECC DDR4 RAM (allocating 4 GB dedicated to JVM heap)"],
            ["Storage / Hard Disk", "10.0 GB free SSD storage", "100.0 GB Enterprise NVMe SSD (RAID 10 configured)"],
            ["Network Interface", "100 Mbps Local Network Interface Card (NIC)", "1.0 Gbps Full-Duplex Redundant Ethernet NIC"],
            ["Display Resolution", "1280 × 720 (HD)", "1920 × 1080 (Full HD) / Responsive mobile viewports"],
        ],
        [1.7, 2.6, 2.7],
    )

    subhead(doc, "Software Requirements Specification")
    add_table(
        doc,
        ["Software Category", "Environment / Component", "Version / Release", "Purpose & Configuration"],
        [
            ["Operating System", "Microsoft Windows 10/11 / Ubuntu Linux", "64-bit architecture", "Host OS for JDK, Apache Tomcat 10+, and MySQL."],
            ["Java Development Kit", "OpenJDK / Oracle JDK", "17 LTS (compiler source/target in pom.xml)", "javac, java, and standard APIs used by servlets and DAOs."],
            ["Build Tool", "Apache Maven", "3.8+", "Dependency resolution, WAR packaging, compiler plugin via Super POM."],
            ["Web Server / Servlet Engine", "Apache Tomcat", "10.0 / 10.1 (Jakarta EE 9 namespace)", "Servlet container for HTTP threads, sessions, and JSP compilation."],
            ["Relational Database", "MySQL Community Server", "8.0+ (MariaDB 10.4+ compatible)", "InnoDB storage for users, posts, votes, and related tables."],
            ["Database Driver", "MySQL Connector/J", "8.3.0", "Type-4 JDBC driver for TCP/IP connections to localhost:3306."],
            ["Password Hashing", "jBCrypt", "0.4", "Adaptive hashing of passwords before persistence."],
            ["JSON Library", "Google Gson", "2.10.1", "Declared for REST-style JSON; vote/bookmark servlets currently write JSON strings."],
            ["View / JSTL", "Jakarta JSP 3.0 + JSTL 2.0", "jakarta.tags.core", "JSP views and JSTL iteration/conditionals."],
            ["Front-End Technologies", "HTML5, CSS3, JavaScript (ES6), Font Awesome 6.4", "W3C / CDN", "Layout, theming, fetch()-based AJAX, icons."],
            ["Development Environment", "VS Code / Eclipse / IntelliJ IDEA / Cursor", "Latest stable", "Source authoring and Maven integration."],
            ["Web Browsers", "Google Chrome, Mozilla Firefox, Microsoft Edge", "Modern Chromium / Gecko", "Client runtime for JSP HTML and sandbox iframe preview."],
        ],
        [1.5, 1.8, 1.5, 2.2],
    )

    subhead(doc, "Technology Stack and Runtime")
    body_para(
        doc,
        "The application is a Maven WAR (packaging war, groupId com.kjc, artifactId student-dev-space, version 1.0-SNAPSHOT). Compiler source and target are Java 17. Servlet and JSP APIs are provided-scope because Tomcat 10+ supplies jakarta.servlet and jakarta.servlet.jsp at runtime. JSTL API and Glassfish JSTL implementation are packaged in the WAR. MySQL Connector/J, jBCrypt, and Gson are compile dependencies.",
    )
    body_para(
        doc,
        "web.xml declares Servlet 5.0 (web-app version 5.0, Jakarta EE namespace), welcome file login.jsp, session-timeout 60, HttpOnly cookie, secure=false (classroom HTTP), and tracking-mode COOKIE. URL mappings are annotation-driven: AuthServlet {/login,/register,/logout}, FeedServlet /feed, PostServlet {/post,/create-post,/post/resolve}, VoteServlet /vote, CommentServlet {/comment/add,/comment/accept}, BookmarkServlet {/bookmark,/bookmarks}, NotificationServlet /notifications, ProfileServlet /profile, SnippetServlet {/snippets,/snippet/create}, SandboxServlet /sandbox, AuthFilter /*.",
    )
    body_para(
        doc,
        "The front end uses a shared navbar and footer JSP include, a global styles.css token theme, and app.js for vote, bookmark, and registration-domain checks. contextPath is expected to be available to scripts so fetch URLs remain correct when the WAR is not deployed at the server root. The database URL in DBConnection includes useSSL=false, allowPublicKeyRetrieval=true, serverTimezone=UTC, and characterEncoding=UTF-8.",
    )

    subhead(doc, "Architecture and Repository Organization")
    body_para(
        doc,
        "The design is a practical MVC arrangement. JSP files are views. Annotated servlets are controllers. DAO classes are the persistence layer. There is no separate service package; business rules such as college-email checks, BCrypt verify, vote toggle, and accept-answer live in DAOs or servlets. This is simpler than the department LMS sample (which had UserServiceImpl) and is an honest description of the Student Dev Space tree.",
    )
    body_para(
        doc,
        "Source root is src/main/java/com/studentdevspace with config, dao, model, and servlet packages. Web root is src/main/webapp with JSP pages at the root, includes/navbar.jsp and includes/footer.jsp, css/styles.css, js/app.js, and WEB-INF/web.xml. schema.sql sits at the project root beside pom.xml. A recommended reading order is: pom.xml and web.xml; AuthFilter and AuthServlet; UserDAO and User; FeedServlet and PostDAO; then vote, comment, bookmark, notification, profile, snippet, and sandbox.",
    )

    subhead(doc, "Relational Data Model")
    body_para(
        doc,
        "users stores full_name, unique email, password_hash, unique reg_number, department, batch_year, bio, role ENUM(STUDENT, MODERATOR, FACULTY), reputation_score (default 10), and created_at. categories stores name, description, and icon_class with six seed rows. posts stores user_id, category_id, title, content, code_snippet (MEDIUMTEXT), code_language, type ENUM(DOUBT, TECH_TALK), category label, is_resolved, view_count, and timestamps. comments store post_id, user_id, content, optional code, is_accepted. votes store user_id plus optional post_id or comment_id and vote_value TINYINT. bookmarks uniquely pair user and post. notifications store recipient, optional sender and post, message, type, is_read. code_snippets store title, description, language, code_content, tags, is_public, fork_count. activity_logs store user_id, action, details, ip_address.",
    )
    body_para(
        doc,
        "Foreign keys from posts, comments, votes, bookmarks, notifications, and snippets to users use ON DELETE CASCADE except notifications.sender_id and activity_logs.user_id which SET NULL. This keeps history when a sender is removed while still deleting a user’s own content. The schema does not CHECK reputation_score ranges or restrict post.type beyond ENUM. Those invariants remain in application code.",
    )

    heading(doc, "6. WORKFLOW OF THE PROJECT")
    subhead(doc, "Level 1 Data Flow Diagram (DFD)")
    body_para(
        doc,
        "The diagram shows user requests entering the servlet processes, data exchanged with the MySQL tables, and HTML or JSON responses returned to the browser. The sandbox preview executes in the browser; it is not a server-side code runner.",
    )
    add_dfd(doc, DFD_OUTPUT)

    subhead(doc, "Request and Response Flow")
    body_para(
        doc,
        "A user opens the deployed context, for example http://localhost:8080/student-dev-space/. The welcome file forwards unauthenticated visitors toward login.jsp through AuthServlet GET /login. AuthFilter inspects every URI. If the path ends with /login, /register, login.jsp, register.jsp, or contains /css/, /js/, /images/, or favicon.ico, the filter calls chain.doFilter. Otherwise it requires an HttpSession attribute named currentUser. Failure redirects to contextPath + \"/login\".",
    )
    body_para(
        doc,
        "After login, the browser is redirected to GET /feed. FeedServlet reads optional query parameters type, category, and q. It loads List<Post> from PostDAO.getAllPosts, counts total and resolved doubts, refreshes unreadNotificationCount, sets request attributes, and forwards to feed.jsp. Subsequent clicks become GET or POST to other servlets. Successful POST actions typically redirect (Post-Redirect-Get) so refresh does not repeat an insert. AJAX endpoints write JSON and do not render JSP.",
    )

    subhead(doc, "Authentication and Registration Flow")
    body_para(
        doc,
        "Login POST supplies email and password. Empty values produce an error attribute and a forward back to login.jsp. UserDAO.authenticateUser selects the user by lowercased email and calls BCrypt.checkpw against password_hash. A match builds a User JavaBean, stores it in a new session, loads unread count, and redirects to /feed. A mismatch shows “Invalid college email or password.” SQLException is surfaced as a database error string on the login page.",
    )
    body_para(
        doc,
        "Registration POST supplies fullName, email, regNumber, department, batchYear, password, and bio. AuthServlet first calls userDAO.isValidKJCEmail. Failure returns a domain-restriction message. On success it constructs a User with role STUDENT (public registration cannot choose FACULTY). UserDAO.registerUser hashes the password and inserts the row. Duplicate email or register number causes executeUpdate to fail or a SQL exception, which is reported as a conflict. Successful registration logs the user in immediately and redirects to /feed rather than forcing a second login.",
    )
    body_para(
        doc,
        "Logout GET /logout invalidates the session if present and redirects to /login?msg=logged_out. login.jsp shows a blue information banner for that query parameter. Client-side script on registerForm additionally blocks submit when the email does not end with the two allowed domains. That check is not a security boundary; a crafted POST still meets UserDAO.",
    )

    subhead(doc, "Feed, Post, and Discussion States")
    body_para(
        doc,
        "A post is either a DOUBT or a TECH_TALK. Doubts additionally use is_resolved. Creating a post from /create-post binds the session user id, trims title and content, optional code, language, type, and category, then inserts and redirects to /post?id={generated}. Opening a post always increments view_count, then loads comments. Comments are ordered with accepted first, then by vote_count descending, then created_at ascending, so a solution stays at the top.",
    )
    body_para(
        doc,
        "Accepting a comment is a three-statement transaction: reset all comments on the post, set the chosen comment accepted, set the post resolved. The servlet then attempts reputation and notification updates. Resolving can also be toggled through POST /post/resolve with parameters postId and resolved. There is no workflow engine; states are boolean and ENUM columns plus the accepted flag.",
    )

    subhead(doc, "Vote, Bookmark, and Notification Flow")
    body_para(
        doc,
        "Clicking a vote button prevents default navigation, reads data-post-id and data-value, and fetch-POSTs to /vote as application/x-www-form-urlencoded. VoteDAO sanitizes the value to +1 or −1. If no row exists it inserts; if the same value exists it deletes (toggle off); otherwise it updates. The net SUM is returned as newVoteCount and written into vote-count-{postId}. Upvotes by a non-author also add +1 reputation and an UPVOTE notification.",
    )
    body_para(
        doc,
        "Bookmark buttons POST to /bookmark. BookmarkDAO.toggleBookmark deletes or inserts the unique pair and returns the new boolean. app.js switches Font Awesome far/fas classes and accent colour. GET /bookmarks lists saved posts newest-first using the bookmark timestamp.",
    )
    body_para(
        doc,
        "NotificationDAO.addNotification inserts is_read=FALSE. The navbar unread count is a session integer refreshed on feed load. Opening /notifications lists up to 50 rows and immediately marks all as read, resetting the badge to zero. This is a read-side workflow: there is no per-item mark-read control in the current JSP.",
    )

    subhead(doc, "Snippet and Sandbox Flow")
    body_para(
        doc,
        "GET /snippets lists public snippets with optional q matching title, description, or tags. POST /snippet/create (mapped on SnippetServlet; the form posts through that servlet) inserts a public snippet and redirects to the gallery. GET /sandbox forwards to sandbox.jsp, which provides a two-pane editor: a textarea for HTML/CSS/JS and an iframe preview updated entirely in the browser. No bytecode is executed on Tomcat for this page.",
    )

    heading(doc, "7. MODULES OF THE PROJECT")
    subhead(doc, "7.1 Phase 1: Core Application Setup and Design")
    body_para(
        doc,
        "Focus: foundational object-oriented domain modelling, JavaBean encapsulation, JDBC connectivity, BCrypt authentication, and the first discussion entities.",
        italic=True,
        first_line=False,
    )
    bullet(doc, "7.1.1 Domain JavaBean entities (com.studentdevspace.model): User.java encapsulates identifiers, college email, BCrypt hash, register number, department, batch year, bio, role, reputation, and created_at. Post.java encapsulates discussion records plus join fields authorName, authorRegNo, authorRole, voteCount, commentCount, and isBookmarkedByCurrentUser. Comment.java, Bookmark.java, Notification.java, and CodeSnippet.java complete the bean set used by later phases but are modelled as ordinary JavaBeans from the start.")
    bullet(doc, "7.1.2 Relational schema and connection utility: schema.sql creates database kjc_student_dev_space with utf8mb4. DBConnection.java loads com.mysql.cj.jdbc.Driver in a static initializer and exposes getConnection() via DriverManager. URL, USER, and PASSWORD are private constants.")
    bullet(doc, "7.1.3 Authentication module: UserDAO.isValidKJCEmail, registerUser, authenticateUser, getUserById, updateProfile, adjustReputation. AuthServlet GET/POST for /login, /register, /logout. login.jsp and register.jsp provide the first HTML forms.")
    bullet(doc, "7.1.4 Core discussion persistence: PostDAO.createPost, getAllPosts, getPostById, incrementViewCount; CommentDAO.addComment; VoteDAO.votePost. These classes establish parameterized SQL and ResultSet mapping.")
    body_para(
        doc,
        "Phase 1 is the minimum runnable story: a Jayantian can register, sign in, and the database can represent a person, a post, a comment, and a vote. Without this layer, later AJAX and snippet modules would have no durable identity.",
    )

    subhead(doc, "7.2 Phase 2: Structured Programming and Reliability")
    body_para(
        doc,
        "Focus: additional persistence modules, unique constraints, transactional integrity on accepted answers, and notification/bookmark reliability.",
        italic=True,
        first_line=False,
    )
    bullet(doc, "7.2.1 BookmarkDAO: isBookmarked, toggleBookmark, getBookmarkedPosts with the same vote/comment aggregates as the feed so saved items render consistently.")
    bullet(doc, "7.2.2 NotificationDAO: addNotification with nullable sender and post, getNotificationsByUserId LIMIT 50, getUnreadCount, markAllAsRead.")
    bullet(doc, "7.2.3 CommentDAO.markAsAccepted: explicit conn.setAutoCommit(false); reset comments; accept one; resolve post; commit or rollback. This is the project’s primary demonstration of atomic multi-statement updates.")
    bullet(doc, "7.2.4 Vote uniqueness: UNIQUE KEY unique_user_post_vote (user_id, post_id) and unique_user_comment_vote prevent double rows at the database, complementing toggle logic in Java.")
    bullet(doc, "7.2.5 Reputation adjustments: UserDAO.adjustReputation uses reputation_score = reputation_score + ? so concurrent increments do not clobber a read-modify-write in the servlet.")
    body_para(
        doc,
        "Reliability in this phase is still classroom-grade. Connections are not pooled. Accepted-answer reputation is granted to the accepting session user in CommentServlet, which may not be the comment author—an integrity issue listed under future work. Filter-based authentication is present, but fine-grained ownership checks are incomplete.",
    )

    subhead(doc, "7.3 Phase 3: Web Interface and Client Interaction")
    body_para(
        doc,
        "Focus: JSP presentation, responsive CSS, JSTL rendering, feed filters, and asynchronous vote/bookmark updates.",
        italic=True,
        first_line=False,
    )
    bullet(doc, "7.3.1 Shared chrome: includes/navbar.jsp and includes/footer.jsp included by every page. Navbar exposes feed, snippets, sandbox, bookmarks, notifications badge, and profile/logout when currentUser is present.")
    bullet(doc, "7.3.2 Community feed (feed.jsp): banner, stats for thread count / total doubts / resolved doubts, type chips (All, Doubts, Tech Talks), category filter, search q, and a card list. Create-post and sandbox buttons sit in the header action bar.")
    bullet(doc, "7.3.3 Auth and composition pages: login.jsp, register.jsp, create-post.jsp, post-detail.jsp, profile.jsp, notifications.jsp, bookmarks.jsp with Font Awesome 6.4 icons and styles.css variables.")
    bullet(doc, "7.3.4 Client scripting (js/app.js): DOMContentLoaded binds .vote-btn and .bookmark-btn to fetch() POST handlers; registerForm blocks non-KJC emails. JSON responses update the DOM without reload.")
    bullet(doc, "7.3.5 VoteServlet and BookmarkServlet POST paths set Content-Type application/json;charset=UTF-8 and print a compact JSON object consumed by app.js.")
    body_para(
        doc,
        "Phase 3 is where the application becomes visibly “web” rather than a set of JDBC methods. The same servlet stack now serves both full documents and XHR endpoints. Client filtering of type and category still round-trips to the server; it is not a purely local array filter, so the database remains the source of truth for search.",
    )

    subhead(doc, "7.4 Phase 4: Server-Side Integration and Execution")
    body_para(
        doc,
        "Focus: snippet repository, sandbox execution in the browser, feed analytics counters, Maven WAR deployment, and remaining servlet integrations.",
        italic=True,
        first_line=False,
    )
    bullet(doc, "7.4.1 SnippetServlet and SnippetDAO: public gallery, search, create with language and tags, LIMIT 50. create-snippet.jsp and snippets.jsp are the views.")
    bullet(doc, "7.4.2 SandboxServlet + sandbox.jsp: GET forwards to a two-column editor/preview. Preview is client-side; this satisfies an “execution” demonstration for web scripting without exposing ProcessBuilder on the server.")
    bullet(doc, "7.4.3 FeedServlet statistics: countTotalDoubts and countResolvedDoubts give Phase 4 dashboard numbers on the home feed.")
    bullet(doc, "7.4.4 ProfileServlet: GET loads another user or self; POST updates name, department, batch year, bio and writes back into the session User.")
    bullet(doc, "7.4.5 Maven WAR: maven-war-plugin 3.3.2, finalName student-dev-space, failOnMissingWebXml false though web.xml is present. Deploy to Tomcat 10 webapps.")
    bullet(doc, "7.4.6 Implementation review: password hashing is already in place (unlike many first-semester samples). Remaining risks are CSRF, XSS encoding, connection pooling, resolve-ownership, JSON escaping, and moving DB secrets out of source.")
    body_para(
        doc,
        "Taken together, the four phases produce one deployable web application rather than four disconnected labs. Each phase still remains recognizable in packages and URL mappings, which is the intent of the project-based practical.",
    )

    heading(doc, "8. SOURCE CODE")
    subhead(doc, "Source Tree and Functional Structure")
    body_para(
        doc,
        "The source root is src/main/java/com/studentdevspace. The model package contains User, Post, Comment, Bookmark, Notification, and CodeSnippet. The dao package contains UserDAO, PostDAO, CommentDAO, VoteDAO, BookmarkDAO, NotificationDAO, and SnippetDAO. The servlet package contains AuthFilter, AuthServlet, FeedServlet, PostServlet, VoteServlet, CommentServlet, BookmarkServlet, NotificationServlet, ProfileServlet, SnippetServlet, and SandboxServlet. The config package contains DBConnection.",
    )
    body_para(
        doc,
        "The web directory contains JSP views (login, register, feed, create-post, post-detail, profile, bookmarks, notifications, snippets, create-snippet, sandbox), includes, css/styles.css, js/app.js, and WEB-INF/web.xml. schema.sql and pom.xml sit at the project root. A practical reading order is to start with web.xml and annotations to learn URL mappings; follow a servlet into a DAO; inspect the mapper methods; then inspect the JSP or JavaScript that presents the result.",
    )
    body_para(
        doc,
        "The listings below are functional extracts. They omit obvious getters where the report already described the bean, and they do not reproduce third-party library source. Line wrapping is for the printed page; the repository remains the authoritative formatting.",
    )

    code_block(doc, "pom.xml: Maven coordinates, Java 17, and core dependencies (extract)", """
<groupId>com.kjc</groupId>
<artifactId>student-dev-space</artifactId>
<version>1.0-SNAPSHOT</version>
<packaging>war</packaging>
<properties>
    <maven.compiler.source>17</maven.compiler.source>
    <maven.compiler.target>17</maven.compiler.target>
</properties>
<!-- jakarta.servlet-api 5.0.0 (provided), jsp-api 3.0.0 (provided),
     JSTL 2.0.0, mysql-connector-j 8.3.0, jbcrypt 0.4, gson 2.10.1 -->
<finalName>student-dev-space</finalName>
""")

    code_block(doc, "web.xml: Welcome file and session configuration", """
<welcome-file-list>
    <welcome-file>login.jsp</welcome-file>
</welcome-file-list>
<session-config>
    <session-timeout>60</session-timeout>
    <cookie-config>
        <http-only>true</http-only>
        <secure>false</secure>
    </cookie-config>
    <tracking-mode>COOKIE</tracking-mode>
</session-config>
""")

    code_block(doc, "DBConnection.java: JDBC driver load and connection factory", """
package com.studentdevspace.config;
public class DBConnection {
    private static final String URL =
        "jdbc:mysql://localhost:3306/kjc_student_dev_space?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC&characterEncoding=UTF-8";
    private static final String USER = "root";
    private static final String PASSWORD = "password";
    static {
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            System.err.println("Fatal: MySQL JDBC Driver missing from classpath!");
            e.printStackTrace();
        }
    }
    public static Connection getConnection() throws SQLException {
        return DriverManager.getConnection(URL, USER, PASSWORD);
    }
}
""")

    code_block(doc, "UserDAO.java: College-domain rule, BCrypt register, and authenticate", """
public boolean isValidKJCEmail(String email) {
    if (email == null) return false;
    String normalized = email.trim().toLowerCase();
    return normalized.endsWith("@kjc.edu.in")
        || normalized.endsWith("@kristujayanti.com");
}
public boolean registerUser(User user, String plainPassword) throws SQLException {
    if (!isValidKJCEmail(user.getEmail())) {
        throw new IllegalArgumentException(
            "Registration is restricted to Kristu Jayanti College!");
    }
    String sql = "INSERT INTO users (full_name, email, password_hash, reg_number, "
        + "department, batch_year, bio, role, reputation_score) "
        + "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)";
    String hashedPassword = BCrypt.hashpw(plainPassword, BCrypt.gensalt(10));
    try (Connection conn = DBConnection.getConnection();
         PreparedStatement stmt = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
        stmt.setString(1, user.getFullName());
        stmt.setString(2, user.getEmail().trim().toLowerCase());
        stmt.setString(3, hashedPassword);
        stmt.setString(4, user.getRegNumber().trim().toUpperCase());
        stmt.setString(5, user.getDepartment() != null ? user.getDepartment() : "Computer Science");
        stmt.setInt(6, user.getBatchYear() > 0 ? user.getBatchYear() : 2026);
        stmt.setString(7, user.getBio() != null ? user.getBio() : "Jayantian Developer");
        stmt.setString(8, user.getRole() != null ? user.getRole() : "STUDENT");
        stmt.setInt(9, 10);
        int affected = stmt.executeUpdate();
        if (affected > 0) {
            try (ResultSet rs = stmt.getGeneratedKeys()) {
                if (rs.next()) user.setId(rs.getInt(1));
            }
            return true;
        }
    }
    return false;
}
public User authenticateUser(String email, String plainPassword) throws SQLException {
    String sql = "SELECT * FROM users WHERE email = ?";
    try (Connection conn = DBConnection.getConnection();
         PreparedStatement stmt = conn.prepareStatement(sql)) {
        stmt.setString(1, email.trim().toLowerCase());
        try (ResultSet rs = stmt.executeQuery()) {
            if (rs.next()) {
                String storedHash = rs.getString("password_hash");
                if (BCrypt.checkpw(plainPassword, storedHash)) {
                    return mapResultSetToUser(rs);
                }
            }
        }
    }
    return null;
}
""")

    code_block(doc, "AuthFilter.java: Session gate for non-public URIs", """
@WebFilter("/*")
public class AuthFilter implements Filter {
    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        HttpServletRequest req = (HttpServletRequest) request;
        HttpServletResponse res = (HttpServletResponse) response;
        String uri = req.getRequestURI();
        boolean isPublic = uri.endsWith("/login") || uri.endsWith("/register")
                || uri.endsWith("/login.jsp") || uri.endsWith("/register.jsp")
                || uri.contains("/css/") || uri.contains("/js/")
                || uri.contains("/images/") || uri.endsWith("/favicon.ico");
        HttpSession session = req.getSession(false);
        boolean loggedIn = (session != null && session.getAttribute("currentUser") != null);
        if (loggedIn || isPublic) {
            chain.doFilter(request, response);
        } else {
            res.sendRedirect(req.getContextPath() + "/login");
        }
    }
}
""")

    code_block(doc, "AuthServlet.java: Login success path (extract)", """
User user = userDAO.authenticateUser(email, password);
if (user != null) {
    HttpSession session = request.getSession(true);
    session.setAttribute("currentUser", user);
    try {
        int unreadCount = notificationDAO.getUnreadCount(user.getId());
        session.setAttribute("unreadNotificationCount", unreadCount);
    } catch (SQLException ignored) {}
    response.sendRedirect(request.getContextPath() + "/feed");
} else {
    request.setAttribute("errorMessage",
        "Invalid college email or password. Please try again.");
    request.getRequestDispatcher("/login.jsp").forward(request, response);
}
""")

    code_block(doc, "FeedServlet.java: Filters, counters, and forward to feed.jsp", """
@WebServlet("/feed")
protected void doGet(HttpServletRequest request, HttpServletResponse response)
        throws ServletException, IOException {
    HttpSession session = request.getSession(false);
    User currentUser = (User) (session != null ? session.getAttribute("currentUser") : null);
    Integer currentUserId = currentUser != null ? currentUser.getId() : null;
    String typeFilter = request.getParameter("type");
    String categoryFilter = request.getParameter("category");
    String searchQuery = request.getParameter("q");
    List<Post> posts = postDAO.getAllPosts(typeFilter, categoryFilter, searchQuery, currentUserId);
    int totalDoubts = postDAO.countTotalDoubts();
    int resolvedDoubts = postDAO.countResolvedDoubts();
    request.setAttribute("posts", posts);
    request.setAttribute("selectedType", typeFilter != null ? typeFilter : "ALL");
    request.setAttribute("selectedCategory", categoryFilter != null ? categoryFilter : "ALL");
    request.setAttribute("searchQuery", searchQuery != null ? searchQuery : "");
    request.setAttribute("totalDoubts", totalDoubts);
    request.setAttribute("resolvedDoubts", resolvedDoubts);
    request.getRequestDispatcher("/feed.jsp").forward(request, response);
}
""")

    code_block(doc, "PostDAO.java: Dynamic feed query with vote and bookmark subselects", """
StringBuilder sql = new StringBuilder(
    "SELECT p.*, u.full_name, u.reg_number, u.role, "
  + "COALESCE(SUM(v.vote_value), 0) AS vote_count, "
  + "(SELECT COUNT(*) FROM comments c WHERE c.post_id = p.id) AS comment_count ");
if (currentUserId != null) {
    sql.append(", (SELECT COUNT(*) FROM bookmarks bm WHERE bm.post_id = p.id "
             + "AND bm.user_id = ?) AS is_bookmarked ");
} else {
    sql.append(", 0 AS is_bookmarked ");
}
sql.append("FROM posts p JOIN users u ON p.user_id = u.id "
         + "LEFT JOIN votes v ON p.id = v.post_id WHERE 1=1 ");
if (typeFilter != null && !typeFilter.equalsIgnoreCase("ALL")) {
    sql.append("AND p.type = ? ");
}
if (categoryFilter != null && !categoryFilter.equalsIgnoreCase("ALL")) {
    sql.append("AND p.category = ? ");
}
if (searchQuery != null && !searchQuery.trim().isEmpty()) {
    sql.append("AND (p.title LIKE ? OR p.content LIKE ? OR p.code_snippet LIKE ?) ");
}
sql.append("GROUP BY p.id ORDER BY p.created_at DESC");
""")

    code_block(doc, "VoteDAO.java: Insert, toggle-off, or switch vote value", """
public int votePost(int userId, int postId, int voteValue) throws SQLException {
    int sanitizedValue = voteValue >= 0 ? 1 : -1;
    // SELECT existing vote_value for (user_id, post_id)
    // if null -> INSERT
    // if equal to sanitizedValue -> DELETE (toggle off)
    // else -> UPDATE vote_value
    String countSql = "SELECT COALESCE(SUM(vote_value), 0) FROM votes WHERE post_id = ?";
    // return net sum for JSON newVoteCount
}
""")

    code_block(doc, "VoteServlet.java: JSON response and reputation side effect", """
@WebServlet("/vote")
response.setContentType("application/json;charset=UTF-8");
int newCount = voteDAO.votePost(currentUser.getId(), postId, value);
if (value > 0) {
    Post post = postDAO.getPostById(postId, null);
    if (post != null && post.getUserId() != currentUser.getId()) {
        userDAO.adjustReputation(post.getUserId(), 1);
        notificationDAO.addNotification(
            post.getUserId(), currentUser.getId(), postId,
            currentUser.getFullName() + " upvoted your post: " + post.getTitle(),
            "UPVOTE");
    }
}
out.print("{\\"success\\": true, \\"newVoteCount\\": " + newCount + "}");
""")

    code_block(doc, "CommentDAO.java: Atomic accept-and-resolve", """
public void markAsAccepted(int commentId, int postId) throws SQLException {
    String resetSql = "UPDATE comments SET is_accepted = FALSE WHERE post_id = ?";
    String acceptSql = "UPDATE comments SET is_accepted = TRUE WHERE id = ?";
    String resolvePostSql = "UPDATE posts SET is_resolved = TRUE WHERE id = ?";
    try (Connection conn = DBConnection.getConnection()) {
        conn.setAutoCommit(false);
        try (PreparedStatement stmtReset = conn.prepareStatement(resetSql);
             PreparedStatement stmtAccept = conn.prepareStatement(acceptSql);
             PreparedStatement stmtResolve = conn.prepareStatement(resolvePostSql)) {
            stmtReset.setInt(1, postId);
            stmtReset.executeUpdate();
            stmtAccept.setInt(1, commentId);
            stmtAccept.executeUpdate();
            stmtResolve.setInt(1, postId);
            stmtResolve.executeUpdate();
            conn.commit();
        } catch (SQLException e) {
            conn.rollback();
            throw e;
        }
    }
}
""")

    code_block(doc, "BookmarkDAO.java: Toggle unique user–post bookmark", """
public boolean toggleBookmark(int userId, int postId) throws SQLException {
    if (isBookmarked(userId, postId)) {
        String deleteSql = "DELETE FROM bookmarks WHERE user_id = ? AND post_id = ?";
        // execute delete, return false (now removed)
    } else {
        String insertSql = "INSERT INTO bookmarks (user_id, post_id) VALUES (?, ?)";
        // execute insert, return true (now saved)
    }
}
""")

    code_block(doc, "SnippetDAO.java: Public gallery search", """
StringBuilder sql = new StringBuilder(
    "SELECT s.*, u.full_name FROM code_snippets s "
  + "JOIN users u ON s.user_id = u.id WHERE s.is_public = TRUE ");
if (search != null && !search.trim().isEmpty()) {
    sql.append("AND (s.title LIKE ? OR s.description LIKE ? OR s.tags LIKE ?) ");
}
sql.append("ORDER BY s.created_at DESC LIMIT 50");
""")

    code_block(doc, "js/app.js: AJAX vote handler (extract)", """
document.querySelectorAll(".vote-btn").forEach(button => {
    button.addEventListener("click", function (e) {
        e.preventDefault();
        const postId = this.getAttribute("data-post-id");
        const value = this.getAttribute("data-value");
        const voteCountEl = document.getElementById("vote-count-" + postId);
        fetch(contextPath + "/vote", {
            method: "POST",
            headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: "postId=" + encodeURIComponent(postId)
                + "&value=" + encodeURIComponent(value)
        })
        .then(res => res.json())
        .then(data => {
            if (data.success && voteCountEl) {
                voteCountEl.textContent = data.newVoteCount;
            }
        });
    });
});
""")

    code_block(doc, "schema.sql: users table (extract)", """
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
""")

    code_block(doc, "schema.sql: posts and votes (extract)", """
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
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS votes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    post_id INT DEFAULT NULL,
    comment_id INT DEFAULT NULL,
    vote_value TINYINT NOT NULL,
    UNIQUE KEY unique_user_post_vote (user_id, post_id),
    UNIQUE KEY unique_user_comment_vote (user_id, comment_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;
""")

    subhead(doc, "SCREENSHOTS")
    body_para(
        doc,
        "The following figures reproduce the supplied application screenshots. Each image is embedded at its original aspect ratio and placed alongside the corresponding implemented view.",
        first_line=False,
    )
    screenshots = [
        ("Screenshot 2026-11-09 145710.png", "Login page with the college account sign-in form."),
        ("Screenshot 2026-11-09 145726.png", "Community feed with discussion cards, feed statistics, and category controls."),
        ("Screenshot 2026-11-09 145739.png", "Create discussion or coding-doubt form."),
        ("Screenshot 2026-11-09 145820.png", "Browser-based HTML, CSS, and JavaScript sandbox with live preview."),
        ("Screenshot 2026-11-09 145858.png", "Public code snippet repository and searchable snippet card."),
        ("Screenshot 2026-11-09 145912.png", "Saved doubts and tech talks page in its empty state."),
        ("Screenshot 2026-11-09 145928.png", "Activity and notification page in its empty state."),
    ]
    for index, (filename, caption) in enumerate(screenshots, start=1):
        image_path = SCREENSHOT_DIR / filename
        if not image_path.is_file():
            raise FileNotFoundError(f"Required project screenshot was not found: {image_path}")
        add_screenshot(doc, index, caption, image_path)
        if index % 2 == 0 and index < len(screenshots):
            add_page_break(doc)

    # extra explanatory pages to reach sample depth
    subhead(doc, "Representative Controller Notes")
    body_para(
        doc,
        "PostServlet.doGet distinguishes /create-post from /post?id=. Missing or unknown ids redirect to /feed. doPost distinguishes /post/resolve from /create-post. Resolve currently trusts the session user. Create-post always sets resolved false and userId from currentUser. CommentServlet splits /comment/accept and /comment/add. Add awards +2 reputation to the commenter and notifies the post owner when they are not the same person. ProfileServlet GET uses optional id or defaults to the session user; POST always updates the session user, not an arbitrary id, which is the correct ownership pattern and should be copied to resolve.",
    )
    body_para(
        doc,
        "NotificationServlet marks all notifications read as a side effect of GET. That is simple but means a GET crawler or a prefetch would clear badges. BookmarkServlet GET renders JSP; POST is JSON. Mixing verbs on one class is acceptable because one servlet maps both /bookmark and /bookmarks and shares a DAO. SandboxServlet is intentionally empty of business logic: it exists so AuthFilter treats /sandbox as an authenticated route mapped to a view.",
    )
    body_para(
        doc,
        "Gson is on the classpath but VoteServlet and BookmarkServlet print JSON by string concatenation. Introducing Gson.toJson on a small Map would avoid broken JSON when SQLException messages contain quotes. That substitution is a one-class change and is listed under future enhancements.",
    )

    heading(doc, "9. FEATURES OF THE PROJECT")
    subhead(doc, "Student and Community Features")
    body_para(
        doc,
        "Students can create an account only with a Kristu Jayanti College email, sign in, and use the feed as the home workspace. They can filter doubts versus tech talks, restrict a category, and search title, body, and code. Each card exposes voting, bookmarking, comment count, and resolved state. Opening a thread increments views and shows the full write-up plus an optional highlighted snippet.",
    )
    body_para(
        doc,
        "A student can answer with optional code, bookmark a thread for later lab work, and inspect a personal notification list. The profile page shows reputation accumulated from upvotes and answers, together with that student’s posts. These capabilities reduce the need to keep lab doubts in disposable chat threads. They do not guarantee that an accepted comment is technically correct; acceptance is a social act by a logged-in user.",
    )

    subhead(doc, "Moderator, Faculty, and Platform Features")
    body_para(
        doc,
        "Roles MODERATOR and FACULTY are first-class ENUM values and appear on cards via authorRole. Seed data includes moderator and faculty demonstration accounts. The same JSP chrome serves these roles; there is no separate staff WAR. Reputation and notifications give faculty a lightweight view of who is helping whom. A dedicated moderation queue is not included.",
    )
    body_para(
        doc,
        "Platform features include BCrypt hashes, prepared statements, unique constraints, HttpOnly session cookies, a 60-minute timeout, JSTL views, AJAX vote/bookmark, snippet gallery, and a teaching sandbox for web scripting. Feed statistics quantify how many doubts exist and how many are marked resolved, which is useful in a lab-course demonstration.",
    )

    subhead(doc, "Search, Persistence, and Usability Features")
    body_para(
        doc,
        "Feed search uses parameterized LIKE on three columns. Snippet search uses title, description, and tags. Indexes exist on user email, register number, post type, post created_at, comment post_id, and unread notifications (user_id, is_read). utf8mb4 supports ordinary student text and most code samples.",
    )
    body_para(
        doc,
        "Usability comes from a consistent dark campus theme, Font Awesome cues, required HTML fields, and in-page vote updates that preserve scroll position—the exact motivation described in the seed tech-talk about fetch() versus full reloads. Formal accessibility testing, keyboard-only audits, and multi-browser sign-off are not claimed.",
    )
    body_para(
        doc,
        "Compared with a library-style CRUD sample, this project’s distinctive features are college-domain lock-in, hashed passwords, community voting, accepted answers as transactions, notifications, bookmarks, snippets, and a client sandbox. Those features are the evidence that Phases 1–4 were implemented as one system.",
    )

    heading(doc, "10. FUTURE ENHANCEMENTS")
    subhead(doc, "Security and Architecture Roadmap")
    body_para(
        doc,
        "Move database credentials out of DBConnection.java into a JNDI DataSource or environment variables, and create a MySQL account with only the privileges this schema needs. Enable SSL to MySQL when the server is not on localhost. Set the session cookie secure flag to true behind HTTPS and change the session identifier after login.",
    )
    body_para(
        doc,
        "Add CSRF tokens to state-changing POST forms and to AJAX vote/bookmark calls. Encode JSP output (JSTL c:out or fn:escapeXml) for titles, bios, comments, and notification messages. Replace hand-built JSON with Gson and a fixed error shape. Rate-limit login and registration. Keep BCrypt; consider raising the cost factor only after measuring Tomcat login latency.",
    )
    body_para(
        doc,
        "Introduce a small service layer for post ownership, accept-answer rights, and reputation rules so servlets do not each reimplement authorization. Verify that /post/resolve and /comment/accept are restricted to the post owner (or faculty). Award accept reputation to the comment author, not solely to the accepting user. Decrement or rebalance reputation when a vote is toggled off.",
    )
    body_para(
        doc,
        "Adopt a connection pool (HikariCP or Tomcat JDBC pool). Add pagination to feed, comments, and snippets. Log with java.util.logging or SLF4J and stop printing raw SQLException traces as the only diagnostics. Write unit tests for UserDAO.isValidKJCEmail and VoteDAO toggle behaviour, plus a servlet-layer test using an in-memory or Testcontainers MySQL.",
    )

    subhead(doc, "Workflow, Data, and Campus Roadmap")
    body_para(
        doc,
        "Wire activity_logs from AuthServlet, PostServlet, and CommentServlet so faculty can audit create/login events. Implement snippet fork using fork_count. Add comment voting through VoteServlet. Consider tags as a real table rather than a comma string. Add password-reset using college email once SMTP is available from the lab.",
    )
    body_para(
        doc,
        "A server-side sandbox, if ever added, must not be Runtime.exec on raw student Java; it should be an isolated container or an external judged API. Until then, keep sandbox.jsp honest as a front-end preview. Optional later features—@mention notifications, Markdown rendering with sanitization, faculty dashboards, batch import of lab groups, and dark/light theme toggle—should wait until authorization, encoding, and pooling are in place.",
    )
    body_para(
        doc,
        "Operationally, document a backup of kjc_student_dev_space, a repeatable mvn clean package, and a Tomcat 10 deployment checklist for the lab. Pin the JDK and Tomcat versions in a short README so another MCA-D student can reproduce the demonstration on a different Windows machine.",
    )

    heading(doc, "11. CONCLUSION")
    subhead(doc, "Conclusion and Project Learning")
    body_para(
        doc,
        "Student Dev Space, developed as part of this project, provides a complete example of a Java-based web application that integrates front-end interfaces, server-side processing, and relational persistence into one campus system. The project shows how Java web programming can support a real student activity—asking and answering coding doubts—rather than only a single-table CRUD exercise.",
    )
    body_para(
        doc,
        "The application follows a structured arrangement in which JSP views interact with servlet controllers, DAO classes, model objects, and MySQL. This separation makes the request path teachable. A vote click in the browser becomes a fetch POST, a VoteServlet JSON response, a VoteDAO toggle, and a SUM query, while an accepted answer becomes three SQL statements in one transaction. Those two paths summarise the technical learning of the practical.",
    )
    body_para(
        doc,
        "The platform supports registration locked to college email, BCrypt login, a filtered community feed, post and comment workflows, AJAX votes and bookmarks, notifications, profiles with reputation, a snippet gallery, and a client-side sandbox. Maven packaging and schema.sql provide a repeatable local deployment. Together they meet the intent of the four-phase Java and Web Programming project.",
    )
    body_para(
        doc,
        "Overall, the project illustrates how servlet technology, JSP, JDBC, and a small amount of ES6 JavaScript combine to solve a college communication problem. It is a foundation for understanding layered web systems, and it remains explicitly a classroom deployment: secrets in source, no CSRF tokens, and incomplete ownership checks are documented rather than hidden.",
    )
    body_para(
        doc,
        "One of the most important learning outcomes was tracing a user operation through layers. When a student submits a doubt, the browser posts to /create-post. PostServlet reads the session User, fills a Post bean, and calls PostDAO.createPost. The DAO inserts a parameterized row, returns a generated key, and the servlet redirects to /post?id=. PostServlet then increments views, loads comments, and forwards to post-detail.jsp. Nothing in that path required the JSP to contain SQL, which is the practical meaning of separating views from persistence.",
    )
    body_para(doc, "The project also strengthened practical knowledge of the following concepts:")
    bullet(doc, "Java Web Development: server-side applications using Jakarta Servlets, JSP, and filters on Tomcat 10.")
    bullet(doc, "MVC-style structure: presentation in JSP, control in annotated servlets, data in DAOs and JavaBeans.")
    bullet(doc, "Database management: InnoDB tables, foreign keys, unique constraints, ENUM types, and utf8mb4.")
    bullet(doc, "DAO pattern: SQL isolated from views; PreparedStatement used for user input.")
    bullet(doc, "Authentication and sessions: BCrypt hashes, HttpSession, AuthFilter, HttpOnly cookies.")
    bullet(doc, "AJAX and JSON: fetch() vote and bookmark updates without full page reload.")
    bullet(doc, "Transactions: accepted-answer updates committed or rolled back as one unit.")
    bullet(doc, "Build and deployment: Maven WAR, finalName student-dev-space, local Tomcat deployment.")
    bullet(doc, "Domain constraints: college-email allow-list as both a UX rule and a server rule.")
    bullet(doc, "Debugging across layers: reading stack traces from JDBC, servlet forwarding, and browser network calls together.")

    body_para(
        doc,
        "In conclusion, Student Dev Space is a coherent first-semester MCA web project. It is ready to be demonstrated from schema.sql and a Tomcat 10 deployment, and it leaves a clear list of professional next steps. The work is submitted as the Project-Based Practical Report for Java and Web Programming by Vinu R., 26MCAD47, MCA-D, under the guidance of Dr. N. Kohila, Kristu Jayanti (Deemed to be University), Academic Year 2026–2027.",
        first_line=True,
    )

    heading(doc, "REFERENCES AND PROJECT ARTEFACTS")
    bullet(doc, "Project source tree: src/main/java/com/studentdevspace (model, dao, servlet, config).")
    bullet(doc, "Web artefacts: src/main/webapp JSP views, includes, css/styles.css, js/app.js, WEB-INF/web.xml.")
    bullet(doc, "Build descriptor: pom.xml (com.kjc:student-dev-space:1.0-SNAPSHOT, Java 17, WAR).")
    bullet(doc, "Database script: schema.sql creating kjc_student_dev_space and seed rows.")
    bullet(doc, "Jakarta Servlet 5.0, Jakarta JSP 3.0, JSTL 2.0, MySQL Connector/J 8.3.0, jBCrypt 0.4, Gson 2.10.1.")
    bullet(doc, "Apache Tomcat 10 documentation for jakarta.* migration from javax.*.")
    bullet(doc, "MySQL 8 InnoDB reference for foreign keys, ENUM, and utf8mb4.")
    bullet(doc, "Department sample Project-Based Practical Report format (cover, contents, hardware/software tables, phase modules, source extracts, features, future work, conclusion).")

    # Additional technical narrative to match 40-page sample depth
    heading(doc, "APPENDIX A — PACKAGE AND URL MAP")
    body_para(
        doc,
        "This appendix restates the mapping a viva examiner can use while browsing the project on a laptop. It does not add new behaviour; it indexes behaviour already described.",
        first_line=False,
    )
    add_table(
        doc,
        ["URL / Pattern", "Class", "View or result", "Phase"],
        [
            ["/login GET/POST", "AuthServlet", "login.jsp / session + redirect /feed", "1"],
            ["/register GET/POST", "AuthServlet", "register.jsp / insert user", "1"],
            ["/logout GET", "AuthServlet", "invalidate session", "1"],
            ["/* (filter)", "AuthFilter", "redirect unauthenticated users", "1"],
            ["/feed", "FeedServlet", "feed.jsp", "3–4"],
            ["/create-post", "PostServlet", "create-post.jsp / insert", "1–3"],
            ["/post", "PostServlet", "post-detail.jsp", "1–3"],
            ["/post/resolve", "PostServlet", "redirect to post", "2"],
            ["/comment/add", "CommentServlet", "redirect to post", "1–2"],
            ["/comment/accept", "CommentServlet", "transaction + redirect", "2"],
            ["/vote POST", "VoteServlet", "JSON newVoteCount", "3"],
            ["/bookmark POST", "BookmarkServlet", "JSON isBookmarked", "2–3"],
            ["/bookmarks GET", "BookmarkServlet", "bookmarks.jsp", "2"],
            ["/notifications", "NotificationServlet", "notifications.jsp", "2"],
            ["/profile", "ProfileServlet", "profile.jsp", "3–4"],
            ["/snippets", "SnippetServlet", "snippets.jsp", "4"],
            ["/snippet/create", "SnippetServlet", "create-snippet.jsp", "4"],
            ["/sandbox", "SandboxServlet", "sandbox.jsp", "4"],
        ],
        [1.7, 1.7, 2.2, 0.8],
    )

    heading(doc, "APPENDIX B — SEED DATA AND DEMONSTRATION SCRIPT")
    body_para(
        doc,
        "After importing schema.sql, three demonstration accounts exist for the student, moderator, and faculty roles. The login page shows the supplied demo account details. Seed credentials are for local demonstration only.",
    )
    add_table(
        doc,
        ["Seed account", "Role", "Purpose"],
        [
            ["Seed account 1", "STUDENT", "Local login and feed demonstration"],
            ["Seed account 2", "MODERATOR", "Role and discussion demonstration"],
            ["Seed account 3", "FACULTY", "Role demonstration"],
        ],
        [2.0, 1.5, 3.0],
    )
    body_para(doc, "Suggested ten-minute viva demonstration:")
    bullet(doc, "Start MySQL and Tomcat 10; deploy student-dev-space.war; confirm context path.")
    bullet(doc, "Open login, authenticate with a local seeded student account, and land on the feed with the sample doubt and tech talk.")
    bullet(doc, "Filter type=DOUBT, search RequestDispatcher, open the thread, show view count increment.")
    bullet(doc, "Add a comment with a Java snippet; show reputation change if commenting as a second user.")
    bullet(doc, "Upvote via AJAX without reload; bookmark the thread; open /bookmarks.")
    bullet(doc, "Open /notifications and show the badge clearing.")
    bullet(doc, "Create a public snippet; search it in /snippets.")
    bullet(doc, "Open /sandbox, type an HTML sample, preview in the iframe.")
    bullet(doc, "Logout, attempt /feed, confirm redirect to /login.")
    bullet(doc, "Attempt registration with gmail.com and show rejection; succeed with a @kjc.edu.in address if a unique email is available.")

    heading(doc, "APPENDIX C — LIMITATIONS REGISTER")
    body_para(
        doc,
        "This register lists defects and absences discovered while reading the source, in the same spirit as the department sample report which distinguished implemented request flow from unused tables.",
        first_line=False,
    )
    add_table(
        doc,
        ["ID", "Observation", "Location", "Severity for lab demo"],
        [
            ["L1", "DB user/password hard-coded", "DBConnection.java", "Acceptable locally"],
            ["L2", "No connection pool", "All DAOs", "Acceptable at small N"],
            ["L3", "Resolve/accept ownership not verified", "PostServlet, CommentServlet", "Should fix before multi-user lab"],
            ["L4", "Accept reputation credited to acceptor", "CommentServlet", "Logic bug"],
            ["L5", "No CSRF tokens", "All POST forms / AJAX", "Classroom HTTP only"],
            ["L6", "JSP text not systematically escaped", "JSP views", "XSS risk on hostile input"],
            ["L7", "JSON built by string concat", "VoteServlet, BookmarkServlet", "Fragile errors"],
            ["L8", "Feed not paginated", "PostDAO.getAllPosts", "Fine for seed data"],
            ["L9", "activity_logs unused by servlets", "schema.sql", "Dead schema for now"],
            ["L10", "fork_count never incremented", "SnippetDAO", "Display-only field"],
            ["L11", "Sandbox is client-only", "sandbox.jsp", "By design"],
            ["L12", "Gson unused at runtime paths", "pom.xml vs servlets", "Harmless extra JAR"],
        ],
        [0.7, 2.6, 2.0, 1.7],
    )
    body_para(
        doc,
        "None of these items prevent a supervised demonstration. They prevent describing the system as production-ready. The main report’s future-enhancement chapter is the remediation plan.",
    )

    heading(doc, "APPENDIX D — ALIGNMENT WITH JAVA AND WEB PROGRAMMING")
    body_para(
        doc,
        "The practical course emphasises Core Java, JDBC, servlets, JSP, sessions, and a web interface. Student Dev Space exercises each of those outcomes in a single narrative. Encapsulation appears in JavaBeans. Inheritance is not forced; composition of DAOs inside servlets is the dominant structure. Exception handling appears as SQLException on persistence methods and as user-facing messages on auth failure. Collections appear as List<Post>, List<Comment>, and parameter lists for dynamic SQL.",
    )
    body_para(
        doc,
        "Web outcomes appear as HTTP GET/POST, request dispatcher forwards, redirects, filters, session attributes, JSP includes, JSTL loops, HTML forms, CSS layout, and fetch(). Database outcomes appear as CREATE TABLE, FK, UNIQUE, INSERT, UPDATE, DELETE, JOIN, subquery, GROUP BY, and transactions. This alignment is why the report organises modules by phase rather than by Java keyword.",
    )
    body_para(
        doc,
        "The candidate’s contribution for evaluation is the integrated Student Dev Space codebase and this documentation. The writing distinguishes what the files do from what a future iteration should do, which is the standard of honesty used in the sample practical report.",
    )

    heading(doc, "APPENDIX E — DETAILED USE-CASE NARRATIVES")
    subhead(doc, "UC-01 Register a Jayantian student")
    body_para(
        doc,
        "Actor: a first-year computing student with a college mailbox. Precondition: Tomcat is running and schema.sql has been applied. The student opens /register, completes full name, email, register number, department, batch year, password, and optional bio. app.js inspects the email suffix. If the suffix is not allowed, submit is cancelled with an alert. If allowed, AuthServlet.handleRegister repeats isValidKJCEmail. A User bean is filled with role STUDENT. UserDAO.registerUser hashes the password with BCrypt gensalt(10) and inserts the row. On success the servlet creates a session immediately, sets unreadNotificationCount to 0, and redirects to /feed so the first experience is the community, not a second login form. On duplicate email or register number the student remains on register.jsp with an error string. Post-condition: a users row exists with reputation_score 10 and a unique email.",
    )
    subhead(doc, "UC-02 Authenticate and land on the feed")
    body_para(
        doc,
        "Actor: a returning student. The student posts email and password to /login. Empty fields fail fast. authenticateUser loads the hash and calls BCrypt.checkpw. Success stores currentUser, loads unread count, redirects to /feed. FeedServlet builds a filtered list. feed.jsp renders stats and cards. AuthFilter will from this point treat the session as logged in. Failure keeps the user on login.jsp with a generic invalid-credentials message that does not reveal whether the email exists. Logout invalidates the session and shows a logged-out banner.",
    )
    subhead(doc, "UC-03 Ask a coding doubt")
    body_para(
        doc,
        "From the navbar Ask / Share control, the student opens create-post.jsp, chooses type DOUBT, a category such as Java & Servlets, a title, a narrative, and optional Java code. PostServlet.doPost constructs a Post, sets resolved false, and inserts via PostDAO.createPost using generated keys. Redirect to /post?id=N opens the canonical thread. getPostById joins the author, sums votes, counts comments, and flags bookmark state. incrementViewCount runs before the select so the author sees at least one view. This use case is the core academic artefact: a doubt with code that classmates can find later by search.",
    )
    subhead(doc, "UC-04 Answer, accept, and resolve")
    body_para(
        doc,
        "A peer opens the thread and posts /comment/add with content and optional code. CommentDAO.addComment inserts is_accepted false. The commenter receives +2 reputation. If the commenter is not the owner, a COMMENT notification is stored. Comments render accepted-first. When the owner (or currently any logged-in user) posts /comment/accept, three updates run in one transaction: all comments on the post lose accepted status, the chosen comment gains it, and the post is_resolved becomes true. A SOLUTION notification is written. The thread now appears as resolved in feed statistics. This is the closest analogue to a library sample’s request lifecycle, except the resource is knowledge rather than a physical book.",
    )
    subhead(doc, "UC-05 Vote and bookmark without reload")
    body_para(
        doc,
        "On feed or detail cards, .vote-btn and .bookmark-btn are bound in app.js. Each click preventDefault and fetch-posts form-urlencoded fields. VoteDAO toggles a unique vote row and returns SUM(vote_value). The DOM node vote-count-{id} is updated. BookmarkDAO toggles a unique bookmark and returns a boolean used to switch icon weight and colour. GET /bookmarks later lists those posts with the same aggregates as the feed, so a saved doubt still shows live vote totals. The educational point is that servlet endpoints can serve JSON as well as JSP, which is a Phase 3 outcome.",
    )
    subhead(doc, "UC-06 Profile, snippets, and sandbox")
    body_para(
        doc,
        "GET /profile without id shows the session user; with id it shows another student. Own profile can POST name, department, batch year, and bio; the session bean is updated so the navbar name changes without re-login. GET /snippets lists public code_snippets. Creating a snippet stores language and tags for search. GET /sandbox is a teaching page: the student types markup in a textarea and a script writes it into an iframe document. No Java compiler runs on the server. Together these use cases complete Phase 4: the student has a profile identity, a reusable snippet shelf, and a place to try web markup during a lab.",
    )

    heading(doc, "APPENDIX F — COMPLETE TABLE LISTINGS")
    body_para(
        doc,
        "The following extracts complete the relational picture begun in Section 5. They are copied from schema.sql with comments removed so the printed report remains compact.",
        first_line=False,
    )
    code_block(doc, "schema.sql: comments, bookmarks, notifications", """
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

CREATE TABLE IF NOT EXISTS bookmarks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    post_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_bookmark (user_id, post_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE
) ENGINE=InnoDB;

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
""")
    code_block(doc, "schema.sql: code_snippets and activity_logs", """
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

CREATE TABLE IF NOT EXISTS activity_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    action VARCHAR(100) NOT NULL,
    details VARCHAR(255) NULL,
    ip_address VARCHAR(45) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB;
""")
    code_block(doc, "schema.sql: categories seed (names only)", """
INSERT INTO categories (name, description, icon_class) VALUES
('Java & Servlets', 'Core OOP, Collections, Multithreading, Jakarta Servlets & JSP', 'fa-coffee'),
('Web Scripting', 'HTML5, CSS3, JavaScript ES6, AJAX & REST APIs', 'fa-globe'),
('Python & AI', 'Python scripting, ML, Data Science & algorithms', 'fa-python'),
('Data Structures', 'Arrays, Linked Lists, Trees, Graphs, Sorting & Searching', 'fa-project-diagram'),
('Database & SQL', 'MySQL, PostgreSQL, JDBC, transactions & indexing', 'fa-database'),
('General Tech', 'Dev tools, Git, Linux, Career & Hackathons', 'fa-laptop-code');
""")

    heading(doc, "APPENDIX G — PRESENTATION LAYER EXTRACTS")
    body_para(
        doc,
        "The department sample report printed validation Java and dashboard dispatch. The equivalent presentation extracts for Student Dev Space are the navbar, the CSS design tokens, and the login card, because those files define the campus look that every servlet forwards into.",
    )
    code_block(doc, "includes/navbar.jsp: authenticated chrome (extract)", """
<nav class="kjc-navbar">
    <div class="nav-container">
        <a href="${pageContext.request.contextPath}/feed" class="nav-brand">
            <span class="brand-badge">KJC</span> Student Dev Space
        </a>
        <c:if test="${not empty sessionScope.currentUser}">
            <div class="nav-search">
                <form action="${pageContext.request.contextPath}/feed" method="GET">
                    <input type="text" name="q" placeholder="Search doubts, tech talks, code...">
                    <button type="submit"><i class="fas fa-search"></i></button>
                </form>
            </div>
            <div class="nav-links">
                <a href=".../feed">Community</a>
                <a href=".../sandbox">Sandbox</a>
                <a href=".../snippets">Snippets</a>
                <a href=".../bookmarks">Saved</a>
                <a href=".../notifications">Alerts
                    <c:if test="${sessionScope.unreadNotificationCount > 0}">
                        <span class="notification-pill">
                            ${sessionScope.unreadNotificationCount}
                        </span>
                    </c:if>
                </a>
                <a href=".../create-post" class="btn btn-accent">Ask / Share</a>
                <a href=".../profile">${sessionScope.currentUser.fullName}</a>
                <a href=".../logout">Logout</a>
            </div>
        </c:if>
    </div>
</nav>
""")
    code_block(doc, "css/styles.css: design tokens (extract)", """
:root {
    --bg-primary: #090d16;
    --bg-secondary: #111827;
    --bg-card: #162032;
    --bg-input: #0d131f;
    --accent: #38bdf8;
    --accent-hover: #0284c7;
    --accent-glow: rgba(56, 189, 248, 0.25);
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --border: #263348;
    --success: #22c55e;
    --warning: #f59e0b;
    --danger: #ef4444;
    --purple: #a855f7;
}
body {
    background-color: var(--bg-primary);
    color: var(--text-primary);
    min-height: 100vh;
}
.kjc-navbar {
    background-color: var(--bg-secondary);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 1000;
}
""")
    code_block(doc, "login.jsp: form action binding (extract)", """
<form action="${pageContext.request.contextPath}/login" method="POST">
    <div class="form-group">
        <label for="email">KJC College Email</label>
        <input type="email" id="email" name="email" class="form-control"
               placeholder="alex.thomas@kjc.edu.in" required>
    </div>
    <div class="form-group">
        <label for="password">Password</label>
        <input type="password" id="password" name="password" class="form-control" required>
    </div>
    <button type="submit" class="btn btn-accent">Login to Dev Space</button>
</form>
""")
    code_block(doc, "js/app.js: college email guard", """
const registerForm = document.getElementById("registerForm");
if (registerForm) {
    registerForm.addEventListener("submit", function (e) {
        const email = document.getElementById("email").value.trim().toLowerCase();
        if (!email.endsWith("@kjc.edu.in")
                && !email.endsWith("@kristujayanti.com")) {
            alert("Restricted Access: Registration is only open to Kristu Jayanti College students!");
            e.preventDefault();
        }
    });
}
""")
    code_block(doc, "ProfileServlet.java: GET other-or-self and POST self-update", """
String userIdStr = request.getParameter("id");
int targetUserId = (userIdStr != null && !userIdStr.trim().isEmpty())
        ? Integer.parseInt(userIdStr)
        : currentUser.getId();
User profileUser = userDAO.getUserById(targetUserId);
List<Post> userPosts = postDAO.getPostsByUserId(targetUserId);
request.setAttribute("isOwnProfile", currentUser.getId() == targetUserId);
// POST:
boolean updated = userDAO.updateProfile(
        currentUser.getId(), fullName, department, batchYear, bio);
if (updated) {
    currentUser.setFullName(fullName);
    currentUser.setDepartment(department);
    currentUser.setBatchYear(batchYear);
    currentUser.setBio(bio);
    session.setAttribute("currentUser", currentUser);
}
""")
    code_block(doc, "NotificationDAO.java: insert and unread count", """
public void addNotification(int recipientUserId, Integer senderId,
        Integer postId, String message, String type) throws SQLException {
    String sql = "INSERT INTO notifications "
        + "(user_id, sender_id, post_id, message, type, is_read) "
        + "VALUES (?, ?, ?, ?, ?, FALSE)";
    // bind recipient; nullable sender and post; message; type or INFO
}
public int getUnreadCount(int userId) throws SQLException {
    String sql = "SELECT COUNT(*) FROM notifications "
               + "WHERE user_id = ? AND is_read = FALSE";
}
public void markAllAsRead(int userId) throws SQLException {
    String sql = "UPDATE notifications SET is_read = TRUE WHERE user_id = ?";
}
""")

    heading(doc, "APPENDIX H — FILE INVENTORY")
    body_para(
        doc,
        "Every Java, JSP, and build file that constitutes the submitted practical is listed so that an examiner can tick the repository against this report.",
        first_line=False,
    )
    add_table(
        doc,
        ["Path", "Role in the system"],
        [
            ["pom.xml", "Maven WAR, Java 17, dependencies"],
            ["schema.sql", "Database, constraints, seed users and posts"],
            ["web.xml", "Welcome file, 60-minute HttpOnly session"],
            ["config/DBConnection.java", "JDBC URL and DriverManager"],
            ["model/User.java", "Account JavaBean"],
            ["model/Post.java", "Thread JavaBean plus join fields"],
            ["model/Comment.java", "Answer JavaBean"],
            ["model/Bookmark.java", "Saved-post JavaBean"],
            ["model/Notification.java", "Alert JavaBean"],
            ["model/CodeSnippet.java", "Gallery JavaBean"],
            ["dao/UserDAO.java", "Register, login, profile, reputation"],
            ["dao/PostDAO.java", "CRUD-ish posts, feed query, counters"],
            ["dao/CommentDAO.java", "Add comments, accept transaction"],
            ["dao/VoteDAO.java", "Toggle post votes, net sum"],
            ["dao/BookmarkDAO.java", "Toggle and list bookmarks"],
            ["dao/NotificationDAO.java", "Insert, list, unread, mark-read"],
            ["dao/SnippetDAO.java", "Create and list public snippets"],
            ["servlet/AuthFilter.java", "Session gate"],
            ["servlet/AuthServlet.java", "Login, register, logout"],
            ["servlet/FeedServlet.java", "Home feed"],
            ["servlet/PostServlet.java", "Create, detail, resolve"],
            ["servlet/CommentServlet.java", "Add and accept comments"],
            ["servlet/VoteServlet.java", "JSON votes"],
            ["servlet/BookmarkServlet.java", "JSON toggle + saved page"],
            ["servlet/NotificationServlet.java", "Inbox"],
            ["servlet/ProfileServlet.java", "View and edit profile"],
            ["servlet/SnippetServlet.java", "Gallery and create"],
            ["servlet/SandboxServlet.java", "Forward to sandbox.jsp"],
            ["webapp/*.jsp", "Views listed in Section 8 screenshots"],
            ["css/styles.css", "Dark campus theme"],
            ["js/app.js", "AJAX and email guard"],
        ],
        [3.0, 3.8],
    )

    heading(doc, "APPENDIX I — LEARNING JOURNAL (EXPANDED)")
    body_para(
        doc,
        "This appendix records what the implementation taught in the language of the first-semester course, without repeating the conclusion bullet list verbatim. It is intended for viva prompts such as “explain JDBC in your project” or “where is the filter used?”",
    )
    body_para(
        doc,
        "JDBC is used exclusively through DAO classes. Each public method opens a Connection from DBConnection.getConnection(), prepares a statement, binds parameters, and closes resources with try-with-resources. Dynamic SQL in PostDAO and SnippetDAO concatenates only constant predicate strings, never raw user text, then binds LIKE patterns as objects. That is the difference between string-built SQL and SQL injection: the shape of the query may vary, the values do not enter the text.",
    )
    body_para(
        doc,
        "Servlets in this project are annotation mapped. That choice reduced web.xml to session policy. The cost is that a reader must open each servlet to see its URL. The appendix A table compensates. doGet is used for safe reads and for logout (which is not idempotent in the HTTP-theory sense but is the conventional teaching pattern). doPost is used for inserts, toggles, and JSON APIs. Forwards keep the URL of the servlet while rendering JSP; redirects change the URL after a successful write.",
    )
    body_para(
        doc,
        "JSP files are not free of logic. They use JSTL c:if and EL sessionScope.currentUser. They also contain inline style attributes for layout grids that could have lived in styles.css. That is a maintenance debt, not a functional defect. The include of navbar and footer is the correct reuse pattern and is why a new page only needs three structural parts: the CSS link, the include, and the main card.",
    )
    body_para(
        doc,
        "Sessions are the authentication memory. The filter is deliberately coarse (/*) with an allow-list. A static file placed outside /css, /js, or /images would be blocked, which is safer than forgetting to protect a new JSP. The welcome file login.jsp can still be requested by name and is on the allow-list so that a user who bookmarks the JSP is not redirected in a loop.",
    )
    body_para(
        doc,
        "BCrypt is the clearest improvement relative to many sample reports that store plain passwords. The implication for the viva is: the DAO never compares password == password. It compares a candidate with a stored hash. Seed hashes must be generated with the same library; the report does not re-print the hash strings at length because they are in schema.sql.",
    )
    body_para(
        doc,
        "Transactions appear once in a fully correct pattern (accept answer) and are absent in vote-plus-reputation, which uses two connections. That contrast is a useful viva answer: not every multi-step feature is yet atomic. Future work should wrap vote, reputation, and notification in one connection if those side effects must succeed together.",
    )
    body_para(
        doc,
        "AJAX taught the difference between request.getRequestDispatcher and a PrintWriter JSON body. The same Tomcat thread handles both. The browser’s fetch Promise is not a second server; it is a second HTTP request. Students who confuse that point can be shown VoteServlet and app.js side by side, as this report does in Section 8.",
    )
    body_para(
        doc,
        "Finally, college-email restriction is both a product rule and a validation example. It is implemented twice on purpose. The JavaScript copy is for immediate feedback; the Java copy is for integrity. Unique constraints on email and register number are the third line of defence. Explaining all three layers is sufficient evidence that the student understands defensive web programming at first-semester level.",
    )

    heading(doc, "APPENDIX J — DEPLOYMENT NOTES FOR THE LAB MACHINE")
    body_para(
        doc,
        "Install JDK 17 and set JAVA_HOME. Install Maven 3.8 or newer. Install MySQL 8 and create a root password that matches DBConnection.PASSWORD, or edit that constant before building. Run schema.sql in MySQL Workbench or the mysql client. In the project root run mvn clean package. Copy target/student-dev-space.war to Tomcat 10 webapps. Start Tomcat. Browse http://localhost:8080/student-dev-space/. Sign in with the documented demo account. If the WAR name or context path differs, update mental notes for fetch contextPath in JSP pages that define the JavaScript variable.",
    )
    body_para(
        doc,
        "Common lab failures: using Tomcat 9 with jakarta.* packages (wrong namespace); forgetting Connector/J because Maven did not run; MySQL rejecting public key retrieval (already allowed in the JDBC URL); session cookie issues if mixing localhost and 127.0.0.1; and leaving an old WAR exploded folder so Tomcat serves stale classes. Delete the exploded student-dev-space directory when redeploying after a Java change.",
    )
    body_para(
        doc,
        "The project is a WAR, not an executable JAR. There is no Spring Boot embedded server. That is consistent with the Java and Web Programming syllabus, which teaches the servlet container as a separate process. The candidate should be able to point to catalina logs if a JSP fails to compile, and to the MySQL error log if a table is missing.",
    )
    body_para(
        doc,
        "This concludes the mapping appendices. Additional laboratory material follows so that a printed copy remains usable during evaluation without opening every source file.",
    )

    heading(doc, "APPENDIX K — SANDBOX AND POST CREATION")
    body_para(
        doc,
        "sandbox.jsp is a Phase 4 teaching surface. It does not compile Java on the server. A two-column grid hosts an editor pane (textarea.editor-pane) and an iframe.preview-pane. A client script reads the textarea and writes to the iframe document, giving immediate HTML/CSS/JS feedback. SandboxServlet exists only to map GET /sandbox through the authentication filter. If a student bookmarks sandbox.jsp by filename, AuthFilter still requires a session unless that exact welcome-style exception is added—currently only login and register JSP names are public.",
    )
    code_block(doc, "sandbox.jsp: layout tokens (extract)", """
.sandbox-layout {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5rem;
    margin-top: 1rem;
}
@media (max-width: 900px) {
    .sandbox-layout { grid-template-columns: 1fr; }
}
.editor-pane {
    width: 100%;
    height: 480px;
    background: #050811;
    color: #38bdf8;
    font-family: 'Fira Code', 'Consolas', monospace;
}
.preview-pane {
    width: 100%;
    height: 480px;
    background: #ffffff;
}
""")
    body_para(
        doc,
        "Post creation is the complementary write path. create-post.jsp posts title, content, codeSnippet, codeLanguage, type, and category. PostServlet trims strings, defaults type to DOUBT and category to Java & Servlets, and refuses to mark a new post resolved. Failure forwards back to the form with errorMessage. Success redirects to the generated id. This Post-Redirect-Get pattern matches the sample LMS report’s dashboard actions and avoids duplicate posts on refresh.",
    )
    code_block(doc, "PostServlet.java: create-post POST (extract)", """
Post post = new Post();
post.setUserId(currentUser.getId());
post.setTitle(title != null ? title.trim() : "");
post.setContent(content != null ? content.trim() : "");
post.setCodeSnippet(codeSnippet != null && !codeSnippet.trim().isEmpty()
        ? codeSnippet.trim() : null);
post.setCodeLanguage(codeLanguage != null ? codeLanguage : "plaintext");
post.setType(type != null ? type : "DOUBT");
post.setCategory(category != null ? category : "Java & Servlets");
post.setResolved(false);
boolean success = postDAO.createPost(post);
if (success) {
    response.sendRedirect(request.getContextPath() + "/post?id=" + post.getId());
} else {
    request.setAttribute("errorMessage", "Failed to publish post.");
    request.getRequestDispatcher("/create-post.jsp").forward(request, response);
}
""")
    body_para(
        doc,
        "View counting is deliberately simple: UPDATE posts SET view_count = view_count + 1 WHERE id = ?. It is not unique-per-user and will increase on every refresh, including the author’s. That is acceptable for a lab metric and should not be described as unique visitors. Feed counters for doubts versus resolved doubts are independent COUNT queries, so they remain correct even if the current filter hides some rows from the card list.",
    )

    heading(doc, "APPENDIX L — ACCEPTANCE CHECKLIST")
    body_para(
        doc,
        "The sample practical report defined behaviour to verify without claiming that tests were executed. The same discipline is applied here. A faculty member or peer can tick the following on a local deployment.",
        first_line=False,
    )
    add_table(
        doc,
        ["ID", "Check", "Expected result"],
        [
            ["T01", "Open app logged out", "Redirect to /login except public assets"],
            ["T02", "Login empty fields", "Error: email and password required"],
            ["T03", "Login wrong password", "Generic invalid credentials"],
            ["T04", "Login demo student", "Redirect /feed, navbar shows name"],
            ["T05", "Register gmail.com", "Rejected by JS and/or UserDAO"],
            ["T06", "Register duplicate email", "Failure message, no second row"],
            ["T07", "Filter type=DOUBT", "Only doubts listed"],
            ["T08", "Search RequestDispatcher", "Seed NPE thread visible"],
            ["T09", "Open post", "view_count increases; comments listed"],
            ["T10", "Add comment with code", "Comment appears; +2 reputation"],
            ["T11", "Accept comment", "Flag, post resolved, counts update"],
            ["T12", "Upvote AJAX", "Count changes without full reload"],
            ["T13", "Upvote again", "Toggle off, sum decreases"],
            ["T14", "Bookmark AJAX", "Icon colour; appears on /bookmarks"],
            ["T15", "Notifications page", "Badge clears to zero"],
            ["T16", "Edit own profile", "Navbar name updates"],
            ["T17", "Create snippet", "Visible in /snippets search"],
            ["T18", "Sandbox preview", "iframe shows typed HTML"],
            ["T19", "Logout then /feed", "Redirect login"],
            ["T20", "SQL injection in search", "LIKE treated as data, no extra tables dropped"],
        ],
        [0.8, 2.4, 3.6],
    )
    body_para(
        doc,
        "T20 is a teaching check: entering a quote or OR 1=1 in q should still be bound as a LIKE pattern. The application will not “drop tables” from the search box because PostDAO uses placeholders. This is the correct first-semester demonstration of prepared statements.",
    )

    heading(doc, "APPENDIX M — GLOSSARY")
    bullet(doc, "AJAX: browser JavaScript that sends HTTP requests (here fetch) and updates the page from JSON without a full reload.")
    bullet(doc, "BCrypt: adaptive password hashing function used in UserDAO.registerUser and authenticateUser.")
    bullet(doc, "DAO: Data Access Object; a class that owns SQL for one aggregate (UserDAO, PostDAO, and others).")
    bullet(doc, "Doubt: post.type value DOUBT; a question that can be resolved.")
    bullet(doc, "Filter: AuthFilter intercepting /* and enforcing currentUser.")
    bullet(doc, "Jakarta EE: the javax-to-jakarta namespace used by Tomcat 10 and this WAR.")
    bullet(doc, "JSP: JavaServer Pages compiled by Tomcat into servlets that emit HTML.")
    bullet(doc, "JSTL: tag library used as jakarta.tags.core in the views.")
    bullet(doc, "PreparedStatement: JDBC object that binds parameters separately from SQL text.")
    bullet(doc, "Reputation: integer on users, adjusted when peers upvote or comment.")
    bullet(doc, "Session: server-side HttpSession storing currentUser and unreadNotificationCount.")
    bullet(doc, "Snippet: a code_snippets row shown in the public gallery, independent of a doubt thread.")
    bullet(doc, "Tech talk: post.type TECH_TALK; a share rather than a question.")
    bullet(doc, "WAR: Web Application Archive produced by Maven as student-dev-space.war.")

    heading(doc, "APPENDIX N — DATA DICTIONARY (SELECTED TABLES)")
    body_para(
        doc,
        "A data dictionary is included so that the printed report can be read beside schema.sql. Only the two most-used tables are expanded column by column; remaining tables follow the same naming style (snake_case, InnoDB, utf8mb4).",
        first_line=False,
    )
    add_table(
        doc,
        ["Column", "Type", "Constraint", "Meaning"],
        [
            ["users.id", "INT", "PK AI", "Surrogate key used as FK everywhere"],
            ["users.full_name", "VARCHAR(100)", "NOT NULL", "Display name on navbar and cards"],
            ["users.email", "VARCHAR(150)", "UNIQUE NOT NULL", "Login identifier; college domain"],
            ["users.password_hash", "VARCHAR(255)", "NOT NULL", "BCrypt hash, never the raw password"],
            ["users.reg_number", "VARCHAR(30)", "UNIQUE NOT NULL", "College register number"],
            ["users.department", "VARCHAR(100)", "DEFAULT CS", "Programme or department label"],
            ["users.batch_year", "INT", "DEFAULT 2026", "Intake year"],
            ["users.bio", "TEXT", "NULL", "Short profile text"],
            ["users.role", "ENUM", "DEFAULT STUDENT", "STUDENT / MODERATOR / FACULTY"],
            ["users.reputation_score", "INT", "DEFAULT 10", "Peer-earned points"],
            ["users.created_at", "TIMESTAMP", "DEFAULT NOW", "Registration time"],
        ],
        [2.0, 1.4, 1.4, 2.2],
    )
    add_table(
        doc,
        ["Column", "Type", "Constraint", "Meaning"],
        [
            ["posts.id", "INT", "PK AI", "Thread key; appears in /post?id="],
            ["posts.user_id", "INT", "FK CASCADE", "Author"],
            ["posts.category_id", "INT", "DEFAULT 1", "Numeric category (partially used)"],
            ["posts.title", "VARCHAR(255)", "NOT NULL", "Card heading and search field"],
            ["posts.content", "TEXT", "NOT NULL", "Narrative body"],
            ["posts.code_snippet", "MEDIUMTEXT", "NULL", "Optional attached code"],
            ["posts.code_language", "VARCHAR(30)", "DEFAULT plaintext", "Highlighter / label"],
            ["posts.type", "ENUM", "NOT NULL", "DOUBT or TECH_TALK"],
            ["posts.category", "VARCHAR(50)", "DEFAULT Java & Servlets", "Filter label used by feed"],
            ["posts.is_resolved", "BOOLEAN", "DEFAULT FALSE", "Doubt closed flag"],
            ["posts.view_count", "INT", "DEFAULT 0", "Increments on each detail GET"],
            ["posts.created_at / updated_at", "TIMESTAMP", "auto", "Ordering and last edit"],
        ],
        [2.2, 1.3, 1.5, 2.0],
    )
    body_para(
        doc,
        "Note that posts.category_id and posts.category currently coexist. Feed filtering uses the string category column. A future normalisation would join categories.id and drop the duplicate label. The report records this honestly because the sample LMS report likewise distinguished book_requests from an unused transactions table.",
    )

    heading(doc, "APPENDIX O — STATEMENT OF ORIGINALITY FOR THE DOCUMENTATION")
    body_para(
        doc,
        "This documentation was prepared from the Student Dev Space source tree belonging to the candidate Vinu R. (26MCAD47, MCA-D). The cover layout follows the department Word template “Java - Project based Learning Documentation format.docx”. Chapter order, table style for hardware and software, phase-wise modules, representative source, screenshot captions, features, future enhancements, and conclusion follow the departmental Project-Based Practical Report format. Narrative claims about behaviour were checked against Java, JSP, JavaScript, web.xml, pom.xml, and schema.sql. Limitations are listed rather than omitted. The seven supplied application screenshots are included in Section 8.",
    )
    body_para(
        doc,
        "Guide name used on the title page is Dr. N. Kohila, matching the Java and Web Programming faculty named on the department sample for the same semester. Course of study is printed as MCA-D as instructed by the candidate. Academic year is 2026–2027.",
    )
    body_para(
        doc,
        "This concludes the appendices. The numbered chapters 1–11 remain the assessed body of the Project-Based Practical Report. Appendices are supporting evidence for viva and for a laboratory examiner walking the source tree on disk.",
    )
    body_para(
        doc,
        "Printed copies should use A4 paper, one-inch margins as set in this file, Times New Roman for prose, and Consolas for listings. The seven supplied screenshots are embedded under their captions in Section 8. The cover logo and formatting are retained from the department template.",
    )
    body_para(
        doc,
        "End of report.",
        first_line=False,
        italic=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )


def main():
    import shutil
    global _indent_next_paragraph
    _indent_next_paragraph = False
    create_dfd(DFD_OUTPUT)
    shutil.copyfile(TEMPLATE, OUTPUT)
    doc = Document(str(OUTPUT))
    fill_cover(doc)
    setup_headers(doc)
    add_toc_table(doc)
    write_body(doc)
    doc.save(str(OUTPUT))
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
