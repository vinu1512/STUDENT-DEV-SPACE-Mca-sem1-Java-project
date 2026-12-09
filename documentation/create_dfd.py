from pathlib import Path
import textwrap

from PIL import Image, ImageDraw, ImageFont


WIDTH = 2100
HEIGHT = 1450
NAVY = "#17365D"
BLUE = "#2878B5"
PALE_BLUE = "#EAF2F8"
INK = "#17212B"
MUTED = "#536273"
WHITE = "#FFFFFF"
LINE = "#536F89"


def _font(size, bold=False):
    filename = "arialbd.ttf" if bold else "arial.ttf"
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / filename), size)


def _centered_text(draw, text, box, font, fill=INK, spacing=8):
    x1, y1, x2, y2 = box
    lines = text.split("\n")
    heights = [draw.textbbox((0, 0), line, font=font)[3] for line in lines]
    block_height = sum(heights) + spacing * (len(lines) - 1)
    y = y1 + (y2 - y1 - block_height) / 2
    for line, line_height in zip(lines, heights):
        bounds = draw.textbbox((0, 0), line, font=font)
        x = x1 + (x2 - x1 - (bounds[2] - bounds[0])) / 2
        draw.text((x, y), line, font=font, fill=fill)
        y += line_height + spacing


def _wrapped(text, width):
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=False))


def _entity(draw, box, title, detail):
    draw.rectangle(box, fill=PALE_BLUE, outline=NAVY, width=5)
    x1, y1, x2, y2 = box
    _centered_text(draw, title, (x1 + 12, y1 + 16, x2 - 12, y1 + 67), _font(32, True), NAVY)
    _centered_text(draw, detail, (x1 + 16, y1 + 66, x2 - 16, y2 - 10), _font(24), INK)


def _process(draw, box, number, title, detail):
    draw.rounded_rectangle(box, radius=28, fill=WHITE, outline=BLUE, width=6)
    x1, y1, x2, y2 = box
    draw.rounded_rectangle((x1 + 18, y1 + 17, x1 + 78, y1 + 77), radius=20, fill=BLUE)
    _centered_text(draw, number, (x1 + 18, y1 + 17, x1 + 78, y1 + 77), _font(27, True), WHITE)
    draw.text((x1 + 98, y1 + 22), title, font=_font(30, True), fill=NAVY)
    _centered_text(draw, _wrapped(detail, 43), (x1 + 24, y1 + 88, x2 - 24, y2 - 13), _font(23), INK, spacing=6)


def _arrow(draw, start, end, color=LINE, width=5, head=16):
    draw.line((start, end), fill=color, width=width)
    x1, y1 = start
    x2, y2 = end
    if abs(x2 - x1) >= abs(y2 - y1):
        direction = 1 if x2 > x1 else -1
        points = [(x2, y2), (x2 - direction * head, y2 - head * 0.65), (x2 - direction * head, y2 + head * 0.65)]
    else:
        direction = 1 if y2 > y1 else -1
        points = [(x2, y2), (x2 - head * 0.65, y2 - direction * head), (x2 + head * 0.65, y2 - direction * head)]
    draw.polygon(points, fill=color)


def create_dfd(output_path):
    image = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(image)

    _centered_text(draw, "STUDENT DEV SPACE", (70, 24, WIDTH - 70, 86), _font(43, True), NAVY)
    _centered_text(draw, "LEVEL 1 DATA FLOW DIAGRAM", (70, 82, WIDTH - 70, 130), _font(28, True), MUTED)

    rows = [
        {
            "center": 285,
            "actor_in": "Credentials / signup\nand logout request",
            "actor_out": "Login page / session\nstatus / redirect",
            "number": "1.0",
            "process": "Authentication and sessions",
            "process_detail": "AuthFilter and AuthServlet\nValidate college email; check BCrypt credentials; create or end session.",
            "store_write": "New or updated user",
            "store_read": "Account lookup",
            "tables": "D1  USERS AND CATEGORIES\nAccount details, hashed password,\nroles, reputation, category list",
        },
        {
            "center": 535,
            "actor_in": "Feed filters, search,\npost request",
            "actor_out": "Filtered feed / thread\npage",
            "number": "2.0",
            "process": "Community feed and discussions",
            "process_detail": "FeedServlet and PostServlet\nSearch and filter threads; create, view, or resolve a doubt or tech talk.",
            "store_write": "Post or resolution change",
            "store_read": "Posts and comments",
            "tables": "D2  POSTS AND COMMENTS\nDiscussion text, code snippets,\naccepted answers, resolution, views",
        },
        {
            "center": 785,
            "actor_in": "Comment / vote /\nbookmark / profile",
            "actor_out": "Updated counts, profile,\nsaved items / alerts",
            "number": "3.0",
            "process": "Community interactions and profiles",
            "process_detail": "Comment, Vote, Bookmark, Notification and Profile servlets\nHandle replies, voting, saved threads, alerts and profile edits.",
            "store_write": "Comments, votes, saved\nitems, alerts or profiles",
            "store_read": "User, post and interaction data",
            "tables": "D3  INTERACTIONS AND PROFILES\nVotes, bookmarks, notifications,\nuser profiles and reputation",
        },
        {
            "center": 1035,
            "actor_in": "Snippet search / save;\nbrowser code input",
            "actor_out": "Snippet gallery /\nbrowser preview",
            "number": "4.0",
            "process": "Code snippets and web sandbox",
            "process_detail": "SnippetServlet and sandbox.jsp\nSearch or save code snippets; the sandbox preview runs in the browser.",
            "store_write": "New code snippet",
            "store_read": "Public snippet search",
            "tables": "D4  SNIPPETS AND AUDIT LOGS\ncode_snippets; activity_logs is\nschema-defined, not fully wired",
        },
    ]

    actor_box = (80, 0, 405, 0)
    process_box = (610, 0, 1255, 0)
    store_box = (1515, 0, 2040, 0)
    for row in rows:
        y = row["center"]
        actor = (actor_box[0], y - 78, actor_box[2], y + 78)
        process = (process_box[0], y - 91, process_box[2], y + 91)
        _entity(draw, actor, "WEB USER", "Student / faculty /\nmoderator")
        _process(draw, process, row["number"], row["process"], row["process_detail"])

        actor_right = actor[2]
        process_left = process[0]
        _arrow(draw, (actor_right, y - 19), (process_left, y - 19))
        _arrow(draw, (process_left, y + 27), (actor_right, y + 27), color=BLUE)
        draw.text((actor_right + 12, y - 79), row["actor_in"], font=_font(17, True), fill=INK)
        draw.text((actor_right + 12, y + 42), row["actor_out"], font=_font(17), fill=BLUE)

        _arrow(draw, (process[2], y - 19), (store_box[0], y - 19))
        _arrow(draw, (store_box[0], y + 27), (process[2], y + 27), color=BLUE)
        draw.text((process[2] + 12, y - 79), row["store_write"], font=_font(17, True), fill=INK)
        draw.text((process[2] + 12, y + 42), row["store_read"], font=_font(17), fill=BLUE)

    # One shared MySQL data store; the row labels map each process to the
    # relevant tables in the actual schema.
    x1, y1, x2, y2 = store_box[0], 175, store_box[2], 1145
    draw.rounded_rectangle((x1, y1, x2, y2), radius=40, fill="#F5F8FB", outline=NAVY, width=6)
    draw.rectangle((x1 + 2, y1 + 50, x2 - 2, y2 - 40), fill="#F5F8FB", outline=None)
    _centered_text(
        draw,
        "MYSQL DATABASE: kjc_student_dev_space",
        (x1 + 20, 132, x2 - 20, 174),
        _font(24, True),
        NAVY,
    )
    store_centers = [285, 535, 785, 1035]
    for index, (row, center) in enumerate(zip(rows, store_centers)):
        if index:
            draw.line((x1 + 25, center - 125, x2 - 25, center - 125), fill="#B8C6D3", width=2)
        _centered_text(draw, row["tables"], (x1 + 26, center - 92, x2 - 25, center + 92), _font(22), INK, spacing=7)

    legend_y = 1200
    draw.line((70, legend_y - 15, WIDTH - 70, legend_y - 15), fill="#B8C6D3", width=2)
    draw.rectangle((100, legend_y + 15, 195, legend_y + 75), fill=PALE_BLUE, outline=NAVY, width=4)
    draw.text((215, legend_y + 25), "External entity", font=_font(21), fill=INK)
    draw.rounded_rectangle((480, legend_y + 15, 575, legend_y + 75), radius=16, fill=WHITE, outline=BLUE, width=4)
    draw.text((595, legend_y + 25), "Process", font=_font(21), fill=INK)
    draw.rectangle((800, legend_y + 15, 895, legend_y + 75), fill="#F5F8FB", outline=NAVY, width=4)
    draw.text((915, legend_y + 25), "Data store", font=_font(21), fill=INK)
    _arrow(draw, (1190, legend_y + 44), (1310, legend_y + 44), color=LINE, width=4, head=14)
    draw.text((1325, legend_y + 25), "Data flow", font=_font(21), fill=INK)

    note = "Each repeated WEB USER box represents the same external entity. HTTP requests and page / JSON responses pass through servlets; sandbox preview is browser-side."
    _centered_text(draw, note, (70, 1295, WIDTH - 70, 1365), _font(19), MUTED)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG", dpi=(240, 240), optimize=True)
    return output_path


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    path = create_dfd(root / "Student Dev Space DFD.png")
    print(f"Wrote {path}")
