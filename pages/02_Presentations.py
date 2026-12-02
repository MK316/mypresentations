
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
