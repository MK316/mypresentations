import json
from datetime import datetime

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Workshops", page_icon="💡", layout="wide")

# ==================================================
# Archive data — add entries here, grouped by year.
# Replace the TBA entry when actual materials are ready.
# ==================================================
LINKS = [
    {
        "year": 2026,
        "date": "",
        "category": "UPCOMING WORKSHOP",
        "title": "TBA",
        "subtitle": "To Be Announced",
        "note": "Workshop details will be available here.",
        "url": "",
        "status": "TBA",
    },
]

# ==================================================
# Header and native HOME navigation
# ==================================================
st.html("""
<style>
.st-key-workshop_header {
    background: linear-gradient(120deg, #91451e, #b65b24);
    border-radius: 12px;
    padding: 28px 34px 34px;
    margin-bottom: 12px;
}
.archive-header-label {
    font-size: 11px; letter-spacing: 2.5px;
    color: #fff0e3; margin-bottom: 18px;
}
.archive-gold-line {
    width: 45px; height: 3px;
    background: #f5cf91; margin-bottom: 18px;
}
.archive-header-title {
    font-size: clamp(28px, 4vw, 38px); font-weight: 600;
    color: white; line-height: 1.3; margin-bottom: 12px;
}
.archive-header-description {
    font-size: 14px; line-height: 1.7; color: #fff0e3;
}
.st-key-workshop_header [data-testid="stPageLink"] a {
    background: rgba(255,255,255,.06);
    border: 1px solid rgba(255,255,255,.35);
    border-radius: 5px; padding: 5px 12px;
    width: fit-content; margin-left: auto;
    color: white !important; text-decoration: none !important;
}
.st-key-workshop_header [data-testid="stPageLink"] a p {
    color: white !important; font-size: 12px; font-weight: 500;
}
.st-key-workshop_header [data-testid="stPageLink"] a:hover {
    background: rgba(255,255,255,.18); border-color: #f5cf91;
}
@media(max-width:700px) {
    .st-key-workshop_header { padding: 22px 20px; }
}
</style>
""")

with st.container(key="workshop_header", border=False):
    left, right = st.columns([5, 1])
    with left:
        st.html('<div class="archive-header-label">ACADEMIC ENGAGEMENT / WORKSHOP ARCHIVE</div>')
    with right:
        st.page_link("HOME.py", label="HOME", icon="🏠")
    st.html("""
        <div class="archive-gold-line"></div>
        <div class="archive-header-title">Workshops</div>
        <div class="archive-header-description">Hands-on learning, collaborative exploration, and professional development.</div>
    """)

# ==================================================
# Chronological numbering (within each year)
# ==================================================
for item in LINKS:
    if item.get("date"):
        item["date"] = datetime.strptime(item["date"], "%Y-%m-%d").strftime("%Y-%m-%d")

LINKS.sort(key=lambda item: item.get("date") or "9999-12-31")
year_counts = {}
for item in LINKS:
    year = item["year"]
    year_counts[year] = year_counts.get(year, 0) + 1
    item["number"] = year_counts[year]
LINKS.sort(key=lambda item: item.get("date") or "9999-12-31", reverse=True)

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
    --dark: #91451e; --main: #a34f20; --gold: #d99455;
    --gray: #79685c; --border: #eaded3; --light: #fdf5ed;
}
* { box-sizing: border-box; }
body { margin: 0; padding: 0; font-family: Inter, "Segoe UI", "Noto Sans KR", sans-serif; color: var(--dark); }
.year-header { display: flex; align-items: center; gap: 20px; margin: 16px 0 22px; }
.year-title { font-size: 30px; font-weight: 600; }
.year-line { flex: 1; height: 2px; background: var(--gold); }
.year-count { font-size: 12px; color: var(--gray); white-space: nowrap; }
.archive-card { background: white; border: 1px solid var(--border); border-left: 4px solid var(--main); border-radius: 9px; padding: 26px; margin-bottom: 18px; }
.archive-card:hover { box-shadow: 0 6px 20px rgba(20,40,63,.09); }
.archive-info { display: flex; gap: 20px; align-items: flex-start; }
.archive-icon { display: flex; align-items: center; justify-content: center; width: 58px; height: 58px; flex-shrink: 0; background: var(--light); border-radius: 8px; font-size: 25px; }
.archive-content { flex: 1; min-width: 0; }
.archive-category { color: var(--main); font-size: 11px; font-weight: 600; letter-spacing: 1.8px; margin-bottom: 12px; }
.archive-title { font-size: 23px; font-weight: 650; line-height: 1.4; margin-bottom: 5px; overflow-wrap: anywhere; }
.archive-subtitle { color: var(--gray); font-size: 16px; line-height: 1.6; margin-bottom: 18px; }
.archive-meta { color: var(--gray); font-size: 13px; line-height: 1.7; }
.card-divider { height: 1px; background: var(--border); margin: 23px 0 18px; }
