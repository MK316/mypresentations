
import json
from pathlib import Path
from datetime import datetime

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Talks & Presentations",
    page_icon="🎤",
    layout="wide"
)

# ==================================================
# Page Header and Home Navigation
# ==================================================

st.html("""
<style>

    .st-key-presentation_header {
        background: linear-gradient(
            120deg, #14283f, #25435f
        );
        border-radius: 12px;
        padding: 28px 34px 34px 34px;
        margin-bottom: 12px;
    }

    .presentation-header-label {
        font-size: 11px;
        letter-spacing: 2.5px;
        color: #bdcddd;
        margin-bottom: 18px;
    }

    .presentation-gold-line {
        width: 45px;
        height: 3px;
        background: #c4a46c;
        margin-bottom: 18px;
    }

    .presentation-header-title {
        font-size: clamp(28px, 4vw, 38px);
        font-weight: 600;
        color: #ffffff;
        line-height: 1.3;
        margin-bottom: 12px;
    }

    .presentation-header-description {
        font-size: 14px;
        line-height: 1.7;
        color: #d3dfeb;
    }

    /* HOME link */

    .st-key-presentation_header [data-testid="stPageLink"] a {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 5px;
        padding: 5px 12px;
        width: fit-content;
        margin-left: auto;
        color: #ffffff !important;
        text-decoration: none !important;
        transition: background 0.2s ease;
    }

    .st-key-presentation_header [data-testid="stPageLink"] a p {
        font-size: 12px;
        font-weight: 500;
        color: #ffffff !important;
    }

    .st-key-presentation_header [data-testid="stPageLink"] a:hover {
        background: rgba(255,255,255,0.18);
        border-color: #c4a46c;
    }

</style>
""")


with st.container(
    key="presentation_header",
    border=False
):

    # --------------------------------------------------
    # Upper section: Label and HOME button
    # --------------------------------------------------

    left, right = st.columns([5, 1])

    with left:
        st.html("""
        <div class="presentation-header-label">
            ACADEMIC ENGAGEMENT / PRESENTATION ARCHIVE
        </div>
        """)

    with right:
        st.page_link(
            "HOME.py",
            label="HOME",
            icon="🏠"
        )

    # --------------------------------------------------
    # Lower section: Title and live clock
    # --------------------------------------------------

    title_col, clock_col = st.columns(
        [3, 1],
        vertical_alignment="bottom"
    )

    with title_col:

        st.html("""
            <div class="presentation-gold-line"></div>

            <div class="presentation-header-title">
                Talks & Presentations
            </div>

            <div class="presentation-header-description">
                Explore presentation materials
                and share academic resources.
            </div>
        """)

    # --------------------------------------------------
    # Live Clock — Seoul, South Korea (KST)
    # --------------------------------------------------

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
                color: #bdcddd;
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
                color: #d3dfeb;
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

            // Display immediately
            updateClock();

            // Update every second
            setInterval(updateClock, 1000);

        </script>

        </body>
        </html>
        """, height=90, scrolling=False)

    
# ==================================================
# Presentation Archive
# Add new presentations by year.
# ==================================================

LINKS = [


    # ----------------------------------------------
    # 2026
    # ----------------------------------------------

    {
        "year": 2026,
        "date": "2026-12-03",
        "category": "POLICY FORUM",
        "title": "AI 시대 교수자의 역할",
        "subtitle": "가르치는 자에서 다시 배우는 자로",
        "note": "2026 하반기 정책포럼",
        "url": "https://docs.google.com/presentation/d/1powkuMYa4ikh8UOUwWMd-p0GqULPy3I-KdQ81ALZWj0/edit?usp=sharing",
        # Optional poster thumbnail: use the "Raw" GitHub URL.
        # Leave it out (or "") for cards without a poster.
        "image": "https://raw.githubusercontent.com/MK316/mypresentations/refs/heads/main/assets/poster261203.jpe",
    },
    {
        "year": 2026,
        "date": "2026-07-27",
        "category": "TCE 특강",
        "title": "중등임용 특강",
        "subtitle": "음성-음운-형태론",
        "note": "한국외국어대학교 영어교육전공 (7/27-28)",
        "url": "",
    },
        {
        "year": 2026,
        "date": "2026-08-24",
        "category": "TCE 특강",
        "title": "중등임용 특강",
        "subtitle": "음성-음운-형태론",
        "note": "한국교원대학교 영어교육과 (8/24-25)",
        "url": "",
    },
    {
        "year": 2026,
        "date": "2026-01-12",
        "category": "AI & Education",
        "title": "Bringing Streamlit into Your Classroom",
        "subtitle": "교수자가 만드는 수업 앱",
        "note": "인문대 AI 연구 모임",
        "url": "https://gnu26112.streamlit.app/",
    },

    # ----------------------------------------------
    # 2025
    # ----------------------------------------------
     {
        "year": 2025,
        "date": "2025-08-14",
        "category": "TCE 특강",
        "title": "중등임용 특강",
        "subtitle": "음성-음운-형태론",
        "note": "2025 한국외국어대학교 영어교육과",
        "url": "",
    },
    
    {
        "year": 2025,
        "date": "2025-03-14",
        "category": "교육 특강",
        "title": "Coding-based Learning apps: Application deployment using Streamlit",
        "subtitle": "스트림릿을 활용한 앱 배포",
        "note": "2025 GNU 사범대학 화학교육과 유기합성연구실",
        "url": "https://gnu-chemistry.streamlit.app/",
    },

    # ----------------------------------------------
    # 2024
    # ----------------------------------------------

    {
        "year": 2024,
        "date": "2024-12-14",
        "category": "AI & Education",
        "title": "AI in Education",
        "subtitle": "현장교사를 위한 앱개발 사례: Python coding, Gradio, Huggingface, Streamlit",
        "note": "2024 제1회 경상 디지털교육나눔 한마당: 경상디지털교육자연합(G-DEAL) & GNU",
        "url": "",
    },
    {
        "year": 2024,
        "date": "2024-05-31",
        "category": "AI & Education",
        "title": "Digital Transformation of Classroom: Plus Coding",
        "subtitle": "교육의 디지털 전환: 코딩 더하기",
        "note": "한국외국어대학교 교육대학원 전문가초청 워크숍 시리즈5: AI, 디지털혁신과 교실의 미래",
        "url": "https://github.com/MK316/workshops/blob/main/20240531_hufs/readme.md",
    },
    # ----------------------------------------------
    # 2023
    # ----------------------------------------------

    {
        "year": 2023,
        "date": "2023-12-06",
        "category": "AI & Education",
        "title": "AI가 열어놓은 세상",
        "subtitle": "ChatGPT와 같은 생성형 AI 도구들의 이해",
        "note": "박물관대학 문화교양아카데미 (GNU 도서관)",
        "url": "",
    },
    {
        "year": 2023,
        "date": "2023-10-30",
        "category": "AI & Education",
        "title": "Digital Proficiency in English Education: What Every Teacher Should Know",
        "subtitle": "영어교육에서의 디지털문해력: 예비교사가 알아야 할 것은?",
        "note": "조선대학교 영어교육과",
        "url": "https://github.com/MK316/workshops/blob/main/2023CSU/readme.md",
    },
    {
        "year": 2023,
        "date": "2023-05-12",
        "category": "AI & Education",
        "title": "AI, Digital Literacy, and Convergence Education",
        "subtitle": "AI, 디지털문해력, 그리고 융합교육 ",
        "note": "GNU 인문학연구소",
        "url": "https://github.com/MK316/workshops/blob/main/20230512_GNU/README.md",
    },
    {
        "year": 2023,
        "date": "2023-01-26",
        "category": "AI & Education",
        "title": "Leveraging the Potential of Spoken data in the AI-Powered Digital Age",
        "subtitle": "AI 기반 디지털 시대, 구어데이터의 잠재력과 활용",
        "note": "연세대학교 음성연구실(ILIS)",
        "url": "https://github.com/MK316/workshops/blob/main/20230126_yonsei/index.md",
    },
    # ----------------------------------------------
    # 2022
    # ----------------------------------------------

    {
        "year": 2022,
        "date": "2022-10-22",
        "category": "Conference talk",
        "title": "Introducing Python & R for Language Research and Education",
        "subtitle": "언어연구 및 교육을 위한 파이썬과 R 소개",
        "note": "2022 팬코리아영어교육학회 국제학술대회",
        "url": "https://github.com/MK316/pketa22/blob/main/README.md",
    },
]


# ==================================================
# Date normalization and chronological numbering
# ==================================================

# Normalize date format
for item in LINKS:
    item["date"] = datetime.strptime(
        item["date"], "%Y-%m-%d"
    ).strftime("%Y-%m-%d")

# Sort chronologically (oldest first)
LINKS.sort(key=lambda x: x["date"])

# Assign presentation numbers within each year
year_counts = {}

for item in LINKS:
    year = item["year"]
    year_counts[year] = year_counts.get(year, 0) + 1
    item["number"] = year_counts[year]

# Display newest presentations first
LINKS.sort(
    key=lambda x: x["date"],
    reverse=True
)


# ==================================================
# Load HTML template
# ==================================================

HTML_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "links_qr.html"
)

if not HTML_PATH.is_file():
    st.error("assets/links_qr.html was not found.")
    st.stop()

html_template = HTML_PATH.read_text(encoding="utf-8")


# ==================================================
# Create year tabs automatically
# ==================================================

years = sorted(
    {item["year"] for item in LINKS},
    reverse=True
)

if not years:
    st.info("No presentations available.")
    st.stop()

# tabs = st.tabs([str(year) for year in years])
tabs = st.tabs([f"〽️ {year}" for year in years])

# ==================================================
# Render presentations by year
# ==================================================

for year, tab in zip(years, tabs):

    with tab:

        # Select presentations for this year
        year_links = [
            item for item in LINKS
            if item["year"] == year
        ]

        # Convert presentation data to JSON
        links_json = json.dumps(
            year_links,
            ensure_ascii=False
        ).replace("</", "<\\/")

        # Insert data into HTML template
        html = html_template.replace(
            "/*__LINKS__*/[]",
            links_json
        )

        # Adjust iframe height
        page_height = max(
            900,
            400 + len(year_links) * 280
        )

        # Render presentation archive
        components.html(
            html,
            height=page_height,
            scrolling=True
        )
