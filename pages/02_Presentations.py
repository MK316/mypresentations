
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
    },
    {
        "year": 2026,
        "date": "2026-07-27",
        "category": "TCE 특강",
        "title": "중등임용 특강",
        "subtitle": "음성-음운-형태론",
        "note": "한국외국어대학교 영어교육전공",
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
        "title": "AI가 열어놓은 세상",
        "subtitle": "ChatGPT와 같은 생성형 AI 도구들의 이해",
        "note": "박물관대학 문화교양아카데미 (GNU 도서관)",
        "url": "https://github.com/MK316/workshops/blob/main/20240531_hufs/readme.md",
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
tabs = st.tabs([f"💦 {year}" for year in years])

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
