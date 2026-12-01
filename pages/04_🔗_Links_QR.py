"""발표·워크숍 자료 바로가기 + QR 코드 만들기 (HTML 화면).
화면은 assets/links_qr.html, 링크 목록은 이 파일의 LINKS에서 관리합니다.
추가 패키지는 필요 없습니다.
"""
import json
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Talks & QR", page_icon="🔗", layout="wide")

# ------------------------------------------
# 자주 여는 링크 목록: 여기만 고치면 됩니다.
# title 앞의 이모지는 카드 아이콘으로 쓰입니다.
# ------------------------------------------
LINKS = [
    {
        "title": "🎤 AI 시대 교수자의 역할",
        "url": "https://docs.google.com/presentation/d/1powkuMYa4ikh8UOUwWMd-p0GqULPy3I-KdQ81ALZWj0/edit?usp=sharing",
        "note": "정책포럼 · 2026. 12. 3.",
    },
    # {"title": "📄 두 번째 자료", "url": "https://...", "note": "설명"},
]

HTML_PATH = Path(__file__).resolve().parent.parent / "assets" / "links_qr.html"

if not HTML_PATH.is_file():
    st.error("assets/links_qr.html 파일이 없습니다.")
    st.stop()

html = HTML_PATH.read_text(encoding="utf-8")
links_json = json.dumps(LINKS, ensure_ascii=False).replace("</", "<\\/")
html = re.sub(r"/\*__LINKS__\*/\[.*?\];", lambda _: links_json + ";", html, count=1)

# 최신 Streamlit은 st.iframe, 예전 버전은 components.html을 사용합니다.
# 높이를 고정해 두어야 QR 팝업이 잘리지 않습니다.
if hasattr(st, "iframe"):
    st.iframe(html, height=820)
else:
    components.html(html, height=820, scrolling=True)
