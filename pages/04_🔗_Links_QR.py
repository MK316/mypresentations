"""Quick links (Google Slides 등) + QR code maker.
Requires: pip install streamlit segno   (requirements.txt에 segno 추가)
"""
import io

import segno
import streamlit as st

st.set_page_config(page_title="Links & QR", page_icon="🔗", layout="wide")

# ------------------------------------------
# 자주 여는 링크 목록: 여기만 고치면 됩니다.
# (이름, 주소, 설명) 형식으로 한 줄씩 추가하세요.
# ------------------------------------------
LINKS = [
    ("📊 20261203 GNU 정책포럼", "https://docs.google.com/presentation/d/1powkuMYa4ikh8UOUwWMd-p0GqULPy3I-KdQ81ALZWj0/edit?usp=sharing", "Google Slides"),
    # ("📄 두 번째 자료", "https://...", "설명"),
]


def make_qr_png(text: str, scale: int = 10) -> bytes:
    """Return a PNG QR code for the given text."""
    buf = io.BytesIO()
    segno.make(text, error="m").save(buf, kind="png", scale=scale, border=2)
    return buf.getvalue()


st.title("🔗 Links & QR")

tab_links, tab_qr = st.tabs(["📌 바로가기", "🔳 QR 코드 만들기"])

# ------------------------------------------
# 1) 바로가기
# ------------------------------------------
with tab_links:
    st.caption("버튼을 누르면 새 탭에서 열립니다. QR을 펼치면 휴대폰이나 다른 기기에서 바로 스캔할 수 있습니다.")
    for i, (title, url, note) in enumerate(LINKS):
        with st.container(border=True):
            left, right = st.columns([3, 1])
            with left:
                st.markdown(f"**{title}**")
                st.caption(note)
            with right:
                st.link_button("열기 ↗", url, use_container_width=True)
            with st.expander("QR 코드 보기"):
                png = make_qr_png(url)
                st.image(png, width=220)
                st.download_button(
                    "QR 이미지 저장 (PNG)", png,
                    file_name=f"qr_link_{i + 1}.png", mime="image/png",
                    key=f"dl_link_{i}",
                )

# ------------------------------------------
# 2) QR 코드 만들기
# ------------------------------------------
with tab_qr:
    st.caption("주소나 문장을 입력하면 QR 코드를 바로 만듭니다. 입력한 내용은 저장되지 않습니다.")
    text = st.text_area("QR에 넣을 주소 또는 텍스트", placeholder="https://...", height=90)
    size = st.slider("크기", min_value=4, max_value=20, value=10,
                     help="숫자가 클수록 큰 이미지가 만들어집니다. 인쇄용은 12 이상을 권장합니다.")
    if text.strip():
        value = text.strip()
        png = make_qr_png(value, scale=size)
        col_img, col_info = st.columns([1, 2])
        with col_img:
            st.image(png, width=260)
        with col_info:
            if value.startswith(("http://", "https://")):
                st.link_button("이 주소 열어 보기 ↗", value)
            st.download_button("QR 이미지 저장 (PNG)", png,
                               file_name="qr_code.png", mime="image/png", key="dl_custom")
            st.caption("수업 자료에 넣을 때는 PNG를 내려받아 슬라이드에 붙여 넣으세요.")
    else:
        st.info("위 칸에 주소를 입력하세요.")
