
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Talks & Presentations",
    page_icon="🎤",
    layout="wide"
)

# --------------------------------------------------
# Presentation Archive
# Add new presentations here.
# --------------------------------------------------

LINKS = [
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
]

# Sort by date (newest first)
# --------------------------------------------------
# Assign chronological numbers within each year
# --------------------------------------------------

from datetime import datetime

# Normalize date format (YYYY-MM-DD)
for item in LINKS:
    item["date"] = datetime.strptime(
        item["date"], "%Y-%m-%d"
    ).strftime("%Y-%m-%d")

# Sort chronologically (oldest first)
LINKS.sort(key=lambda x: x["date"])

# Assign presentation numbers by year
year_counts = {}

for item in LINKS:
    year = item["year"]
    year_counts[year] = year_counts.get(year, 0) + 1
    item["number"] = year_counts[year]

# Display newest presentations first
LINKS.sort(key=lambda x: x["date"], reverse=True)

# --------------------------------------------------
# Load HTML
# --------------------------------------------------

HTML_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "links_qr.html"
)

if not HTML_PATH.is_file():
    st.error("assets/links_qr.html was not found.")
    st.stop()

html = HTML_PATH.read_text(encoding="utf-8")

links_json = json.dumps(
    LINKS, ensure_ascii=False
).replace("</", "<\\/")

html = html.replace(
    "/*__LINKS__*/[]",
    links_json
)

# --------------------------------------------------
# Render the page
# --------------------------------------------------

page_height = max(900, 400 + len(LINKS) * 280)

components.html(
    html,
    height=page_height,
    scrolling=True
)
