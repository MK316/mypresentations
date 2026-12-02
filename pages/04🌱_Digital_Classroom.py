import json

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Digital Classroom", page_icon="🎓", layout="wide")

# ==================================================
# UPDATE HERE — edit the data lists below.
# Empty URLs show a neutral "Coming soon" message.
# ==================================================

# 1. Digital classroom — newest semester appears first.
# semester: Spring / Summer / Fall / Winter
CLASSROOMS = [

    # ==========================================
    # 2027 Spring Semester
    # ==========================================



    # ==========================================
    # 2026 Fall Semester
    # ==========================================

    {
        "year": 2026,
        "semester": "Fall",
        "title": "Digital Literacy and English Education",
        "description": "Course materials, learning activities, and projects.",
        "url": "https://dlclass.streamlit.app",
    },
    {
        "year": 2026,
        "semester": "Fall",
        "title": "English Phonology",
        "description": "Course materials, learning activities, and projects.",
        "url": "https://englishphonology.streamlit.app",
    },
    {
        "year": 2026,
        "semester": "Fall",
        "title": "English Linguistics: Special Topics II",
        "description": "Course materials, learning activities, and projects.",
        "url": "https://englishlinguistics.streamlit.app",
    },
    {
        "year": 2026,
        "semester": "Fall",
        "title": "Graduate Seminar",
        "description": "Course materials, learning activities, and projects.",
        "url": "",
    },
    # ==========================================
    # 2026 Spring Semester
    # ==========================================

    {
        "year": 2026,
        "semester": "Spring",
        "title": "English Pronunciation",
        "description": "Course materials, learning activities, and projects.",
        "url": "https://engpro.streamlit.app",
    },
    {
        "year": 2026,
        "semester": "Spring",
        "title": "English Phonetics",
        "description": "Course materials, learning activities, and projects.",
        "url": "https://englishphonetics.streamlit.app",
    },
    {
        "year": 2026,
        "semester": "Spring",
        "title": "Graduate Course",
        "description": "Course materials, learning activities, and projects.",
        "url": "",
    },


    # ==========================================
    # 2025 Fall Semester
    # ==========================================



]

# ==================================================
# Header and native HOME navigation
# ==================================================
st.html("""
<style>
.st-key-resource_header {
    background: linear-gradient(120deg, #641f32, #87354a);
    border-radius: 12px;
    padding: 28px 34px 34px;
    margin-bottom: 12px;
}
.archive-header-label {
    font-size: 11px; letter-spacing: 2.5px;
    color: #f9e4e8; margin-bottom: 18px;
}
.archive-gold-line {
    width: 45px; height: 3px;
    background: #e6b6a1; margin-bottom: 18px;
}
.archive-header-title {
    font-size: clamp(28px, 4vw, 38px); font-weight: 600;
    color: white; line-height: 1.3; margin-bottom: 12px;
}
.archive-header-description {
    font-size: 14px; line-height: 1.7; color: #f9e4e8;
}
.st-key-resource_header [data-testid="stPageLink"] a {
    background: rgba(255,255,255,.06);
    border: 1px solid rgba(255,255,255,.35);
    border-radius: 5px; padding: 5px 12px;
    width: fit-content; margin-left: auto;
    color: white !important; text-decoration: none !important;
}
.st-key-resource_header [data-testid="stPageLink"] a p {
    color: white !important; font-size: 12px; font-weight: 500;
}
.st-key-resource_header [data-testid="stPageLink"] a:hover {
    background: rgba(255,255,255,.18); border-color: #e6b6a1;
}
@media(max-width:700px) {
    .st-key-resource_header { padding: 22px 20px; }
}
</style>
""")


with st.container(key="resource_header", border=False):

    # Upper section: Label and HOME button

    left, right = st.columns([5, 1])

    with left:
        st.html("""
            <div class="archive-header-label">
                TEACHING & LEARNING / DIGITAL CLASSROOM
            </div>
        """)

    with right:
        st.page_link(
            "HOME.py",
            label="HOME",
            icon="🏠"
        )

    # Lower section: Title and live clock

    title_col, clock_col = st.columns(
        [3, 1],
        vertical_alignment="bottom"
    )

    with title_col:

        st.html("""
            <div class="archive-gold-line"></div>

            <div class="archive-header-title">
                Digital Classroom
            </div>

            <div class="archive-header-description">
                Access course websites, learning activities,
                and materials by semester.
            </div>
        """)

    with clock_col:

        components.html("""
        <!DOCTYPE html>
        <html lang="en">

        <head>
        <meta charset="UTF-8">

        <style>

            body {
                margin: 0;
                padding: 0;
                background: transparent;
                font-family: "Inter", "Segoe UI", sans-serif;
            }

            .clock-container {
                text-align: right;
                padding: 4px 0;
            }

            .clock-label {
                font-size: 10px;
                letter-spacing: 2px;
                font-weight: 500;
                color: #e6b6c3;
                margin-bottom: 5px;
            }

            .clock-time {
                font-size: 25px;
                font-weight: 500;
                letter-spacing: 1.5px;
                font-variant-numeric: tabular-nums;
                color: #ffffff;
            }

            .clock-date {
                font-size: 11px;
                color: #f9e4e8;
                margin-top: 5px;
            }

        </style>
        </head>

        <body>

        <div class="clock-container">

            <div class="clock-label">
                SEOUL · KST
            </div>

            <div class="clock-time" id="clock"></div>

            <div class="clock-date" id="date"></div>

        </div>

        <script>

            const timeFormatter = new Intl.DateTimeFormat(
                "en-GB", {
                    timeZone: "Asia/Seoul",
                    hour: "2-digit",
                    minute: "2-digit",
                    second: "2-digit",
                    hourCycle: "h23"
                }
            );

            const dateFormatter = new Intl.DateTimeFormat(
                "en-US", {
                    timeZone: "Asia/Seoul",
                    weekday: "long",
                    year: "numeric",
                    month: "long",
                    day: "numeric"
                }
            );

            function updateClock() {

                const now = new Date();

                document.getElementById("clock").textContent =
                    timeFormatter.format(now);

                document.getElementById("date").textContent =
                    dateFormatter.format(now);

            }

            updateClock();

            setInterval(updateClock, 1000);

        </script>

        </body>
        </html>
        """, height=90, scrolling=False)

# ==================================================
# Self-contained HTML template (no separate asset needed)
# ==================================================
HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<style>
:root {
    --dark: #641f32; --main: #87354a; --gold: #c99aa7;
    --gray: #73535c; --border: #e8d6db; --light: #faf0f2;
}
* { box-sizing: border-box; }
body { margin: 0; padding: 0; font-family: Inter, "Segoe UI", "Noto Sans KR", sans-serif; color: var(--dark); }
.year-header { display: flex; align-items: center; gap: 20px; margin: 16px 0 22px; }
.year-title { font-size: clamp(20px, 3vw, 28px); font-weight: 600; }
.section-intro { margin: -8px 0 22px; }
.semester-heading { font-size: 19px; color: var(--main); margin: 24px 0 12px; }
.year-line { flex: 1; height: 2px; background: var(--gold); }
.year-count { font-size: 12px; color: var(--gray); white-space: nowrap; }
.archive-card { background: white; border: 1px solid var(--border); border-left: 4px solid var(--main); border-radius: 9px; padding: 26px; margin-bottom: 18px; }
.archive-card:hover { box-shadow: 0 6px 20px rgba(100,31,50,.09); }
.archive-info { display: flex; gap: 20px; align-items: flex-start; }
.archive-icon { display: flex; align-items: center; justify-content: center; width: 58px; height: 58px; flex-shrink: 0; background: var(--light); border-radius: 8px; font-size: 25px; }
.archive-content { flex: 1; min-width: 0; }
.archive-category { color: var(--main); font-size: 11px; font-weight: 600; letter-spacing: 1.8px; margin-bottom: 12px; }
.archive-title { font-size: 23px; font-weight: 650; line-height: 1.4; margin-bottom: 5px; overflow-wrap: anywhere; }
.archive-subtitle { color: var(--gray); font-size: 16px; line-height: 1.6; margin-bottom: 18px; }
.archive-meta { color: var(--gray); font-size: 13px; line-height: 1.7; }
.card-divider { height: 1px; background: var(--border); margin: 23px 0 18px; }
.actions { display: flex; gap: 12px; }
.btn { display: inline-flex; align-items: center; justify-content: center; flex: 1; padding: 13px 18px; border-radius: 6px; font: 600 14px Inter, "Segoe UI", sans-serif; cursor: pointer; text-decoration: none; }
.btn-primary { background: var(--dark); color: white; border: 1px solid var(--dark); }
.btn-primary:hover { background: var(--main); }
.btn-outline { background: white; color: var(--dark); border: 1px solid var(--border); }
.btn-outline:hover { background: var(--light); }
.btn:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
.pending-material { width: 100%; padding: 13px 18px; background: var(--light); border: 1px solid var(--border); border-radius: 6px; color: var(--gray); font-size: 13px; text-align: center; }
dialog { border: none; border-radius: 14px; padding: 28px; width: min(480px, 94vw); max-height: 94vh; overflow-y: auto; text-align: center; color: var(--dark); box-shadow: 0 20px 70px rgba(0,0,0,.25); }
dialog::backdrop { background: rgba(10,25,40,.72); }
.modal-label { color: var(--main); font-size: 11px; letter-spacing: 2px; margin-bottom: 12px; }
.modal-title { font-size: 22px; font-weight: 600; margin-bottom: 12px; }
.modal-description { color: var(--gray); font-size: 13px; line-height: 1.6; }
#qrcode { display: flex; justify-content: center; padding: 24px; background: white; margin: 12px auto; }
#qrcode img, #qrcode canvas { max-width: 100%; height: auto; image-rendering: pixelated; }
#share-link { width: 100%; padding: 10px; border: 1px solid var(--border); border-radius: 5px; font-size: 12px; color: var(--gray); }
.modal-actions { display: flex; gap: 8px; margin-top: 12px; flex-wrap: wrap; }
.modal-actions .btn { font-size: 12px; }
#status { min-height: 18px; font-size: 12px; color: var(--gray); margin-top: 8px; }
.close-btn { width: 100%; padding: 12px; margin-top: 10px; background: var(--light); border: none; border-radius: 6px; color: var(--gray); cursor: pointer; }
.footer { text-align: center; padding: 25px 10px; border-top: 1px solid var(--border); color: var(--gray); font-size: 12px; line-height: 1.8; margin-top: 40px; }
.footer-motto { font-size: 10px; color: var(--main); letter-spacing: 2px; margin-top: 12px; }
@media(max-width:600px) {
    .archive-card { padding: 18px; } .archive-info { gap: 12px; }
    .archive-icon { width: 42px; height: 42px; font-size: 20px; }
    .year-header { gap: 8px; flex-wrap: wrap; }
    .archive-title { font-size: 19px; } .actions { flex-direction: column; }
    dialog { padding: 18px; }
}
</style>
</head>
<body>
<main id="archive"></main>
<footer class="footer">
    <strong>Department of English Education</strong><br>
    Gyeongsang National University
    <div class="footer-motto">TEACH · EXPLORE · LEARN</div>
</footer>
<dialog id="qr-modal">
    <div class="modal-label">SHARE THIS RESOURCE</div>
    <div class="modal-title" id="qr-title"></div>
    <div class="modal-description">Scan the QR code to access the materials.</div>
    <div id="qrcode"></div>
    <input id="share-link" type="text" aria-label="Material link" readonly>
    <div class="modal-actions">
        <button class="btn btn-outline" id="copy-btn">Copy Link</button>
        <button class="btn btn-primary" id="download-btn">Save QR Code</button>
    </div>
    <div id="status" role="status"></div>
    <button class="close-btn" id="close-btn">Close</button>
</dialog>
<script>
const DATA = /*__DATA__*/{};
const LINKS = DATA.items;
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, c => ({
        "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
    })[c]);
}
function formatDate(date) {
    if (!date) return "";
    return new Date(date + "T00:00:00").toLocaleDateString("en-US", {
        year:"numeric", month:"long", day:"numeric"
    });
}
function validURL(value) {
    try {
        const url = new URL(value);
        return ["https:", "http:"].includes(url.protocol) ? url.href : "";
    } catch { return ""; }
}
const archive = document.getElementById("archive");
const heading = document.createElement("div");
heading.className = "year-header";
heading.innerHTML = `<div class="year-title">${escapeHTML(DATA.title)}</div>
    <div class="year-line"></div>
    <div class="year-count">${LINKS.length} ${escapeHTML(DATA.countLabel)}</div>`;
archive.appendChild(heading);
const intro = document.createElement("p");
intro.className = "archive-meta section-intro";
intro.textContent = DATA.description;
archive.appendChild(intro);
if (!LINKS.length) {
    const empty = document.createElement("div");
    empty.className = "pending-material";
    empty.textContent = "More resources coming soon.";
    archive.appendChild(empty);
}
let previousGroup = null;
LINKS.forEach((item, index) => {
    if (item.group && item.group !== previousGroup) {
        const group = document.createElement("h2");
        group.className = "semester-heading";
        group.textContent = item.group;
        archive.appendChild(group);
        previousGroup = item.group;
    }
    const card = document.createElement("article");
    card.className = "archive-card";
    const url = validURL(item.url);
    const dateText = formatDate(item.date);
    const metadata = [item.source, dateText].filter(Boolean).map(escapeHTML).join(" · ");
    card.innerHTML = `
        <div class="archive-info">
            <div class="archive-icon">${escapeHTML(item.icon || DATA.icon)}</div>
            <div class="archive-content">
                <div class="archive-category">${escapeHTML(item.type || DATA.label)}</div>
                <div class="archive-title">${escapeHTML(item.title)}</div>
                <div class="archive-subtitle">${escapeHTML(item.description)}</div>
                ${metadata ? `<div class="archive-meta">${metadata}</div>` : ""}
            </div>
        </div>
        <div class="card-divider"></div>
        <div class="actions">${url ? `
            <a class="btn btn-primary" href="${escapeHTML(url)}" target="_blank" rel="noopener noreferrer">${escapeHTML(item.button || DATA.button)} ↗</a>
            <button class="btn btn-outline qr-button">▦ QR Code</button>
        ` : `
            <div class="pending-material">${item.status === "private" ? "🔒 Materials not publicly available" : "◷ Link coming soon"}</div>
        `}</div>`;
    card.querySelector(".qr-button")?.addEventListener("click", () => showQR(index));
    archive.appendChild(card);
});
const modal = document.getElementById("qr-modal");
const qr = document.getElementById("qrcode");
const share = document.getElementById("share-link");
const status = document.getElementById("status");
let current = null;
function showQR(index) {
    current = LINKS[index];
    document.getElementById("qr-title").textContent = current.title;
    share.value = validURL(current.url);
    qr.innerHTML = ""; status.textContent = "";
    modal.showModal();
    if (typeof QRCode === "undefined") {
        qr.textContent = "QR code library could not be loaded. Please use the link below.";
        return;
    }
    new QRCode(qr, {text: share.value, width: 280, height: 280,
        colorDark: "#14283f", colorLight: "#ffffff", correctLevel: QRCode.CorrectLevel.M});
}
document.getElementById("copy-btn").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(share.value); status.textContent = "Link copied."; }
    catch { share.focus(); share.select(); status.textContent = "Select and copy the link manually."; }
});
document.getElementById("download-btn").addEventListener("click", () => {
    const source = qr.querySelector("canvas");
    if (!source) { status.textContent = "QR code is not available."; return; }
    const margin = 40, canvas = document.createElement("canvas");
    canvas.width = source.width + margin * 2; canvas.height = source.height + margin * 2;
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#ffffff"; ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.drawImage(source,margin,margin);
    const a = document.createElement("a");
    a.download = "resource_QR.png";
    a.href = canvas.toDataURL("image/png"); a.click();
});
document.getElementById("close-btn").addEventListener("click", () => modal.close());
modal.addEventListener("click", e => { if (e.target === modal) modal.close(); });
</script>
</body>
</html>
"""

# ==================================================
# Category tabs — fixed order, automatic rendering
# ==================================================
semester_order = {"Spring": 1, "Summer": 2, "Fall": 3, "Winter": 4}
classrooms = sorted(
    CLASSROOMS,
    key=lambda item: (item["year"], semester_order.get(item["semester"], 0)),
    reverse=True,
)

def render_section(section):
    payload = json.dumps(section, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("/*__DATA__*/{}", payload)
    page_height = max(700, 260 + len(section["items"]) * 270)
    components.html(html, height=page_height, scrolling=True)


# Semester tabs — newest first.
semesters = sorted(
    {(item["year"], item["semester"]) for item in classrooms},
    key=lambda pair: (pair[0], semester_order.get(pair[1], 0)),
    reverse=True,
)
if not semesters:
    st.info("Classroom links coming soon.")
else:
    semester_tabs = st.tabs([f"🍃 {semester} {year}" for year, semester in semesters])
    for (year, semester), tab in zip(semesters, semester_tabs):
        with tab:
            courses = [item for item in classrooms if item["year"] == year and item["semester"] == semester]
            render_section({
                "title": f"{semester} {year}",
                "description": "Course websites and learning materials.",
                "icon": "🎓", "label": "COURSE CLASSROOM",
                "button": "Enter Classroom",
                "countLabel": "course" if len(courses) == 1 else "courses",
                "items": courses,
            })
