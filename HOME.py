from pathlib import Path
import base64
import streamlit as st

st.set_page_config(
    page_title="MK316's Academic Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# GIF file (relative to HOME.py)
GIF_PATH = Path(__file__).resolve().parent / "assets" / "my_learning_journey.gif"

# Minimal white welcome page; keep native sidebar navigation.
st.html("""
<style>
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stHeader"] {
        background: #ffffff;
    }
    .welcome-home {
        max-width: 760px;
        margin: 0 auto;
        padding: clamp(32px, 7vh, 80px) 16px 32px;
        text-align: center;
        font-family: "Inter", "Segoe UI", sans-serif;
        color: #19334d;
    }
    .welcome-home h1 {
        font-size: clamp(25px, 4vw, 38px);
        font-weight: 600;
        letter-spacing: -0.6px;
        line-height: 1.3;
        margin: 0 0 16px;
        color: #19334d;
        padding: 0;
    }
    .welcome-home .journey {
        display: block;
        width: min(100%, 354px);
        height: auto;
        margin: 20px auto 18px;
        background: white;
    }
    .welcome-home .motto {
        font-size: clamp(15px, 2.2vw, 19px);
        line-height: 1.75;
        color: #5481a3;
        font-style: italic;
        margin: 0 auto;
    }
    .welcome-home .subtitle {
        font-size: 13px;
        line-height: 1.7;
        color: #58697a;
        margin-top: 14px;
    }
</style>
""")

if GIF_PATH.is_file():
    gif_data = base64.b64encode(GIF_PATH.read_bytes()).decode("ascii")
    image_html = (
        f'<img class="journey" src="data:image/gif;base64,{gif_data}" '
        'alt="A professor continually learning about AI, teaching, and collaborating with students.">'
    )
else:
    image_html = ""

st.html(f"""
<div class="welcome-home">
    <h1>Welcome to MK316's Academic Hub</h1>
    {image_html}
    <div class="motto">In the age of AI, teaching begins with learning.</div>
    <div class="subtitle">A space to learn, share, and explore.</div>
</div>
""")
