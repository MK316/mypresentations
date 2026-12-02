
from pathlib import Path
import base64

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MK316's Academic Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# GIF file (relative to HOME.py)
# --------------------------------------------------

GIF_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "ai_learning.gif"
)

# --------------------------------------------------
# Minimal white welcome page
# --------------------------------------------------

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
        padding: clamp(10px, 3vh, 32px) 16px 32px;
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

# --------------------------------------------------
# Live Clock — Seoul, South Korea (KST)
# --------------------------------------------------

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
        padding: 4px 12px;
    }

    .clock-label {
        font-size: 10px;
        letter-spacing: 2px;
        font-weight: 500;
        color: #8795a3;
        margin-bottom: 5px;
    }

    .clock-time {
        font-size: 25px;
        font-weight: 500;
        letter-spacing: 1.5px;
        font-variant-numeric: tabular-nums;
        color: #19334d;
    }

    .clock-date {
        font-size: 11px;
        color: #8795a3;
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

# --------------------------------------------------
# Load animated GIF
# --------------------------------------------------

if GIF_PATH.is_file():

    gif_data = base64.b64encode(
        GIF_PATH.read_bytes()
    ).decode("ascii")

    image_html = (
        f'<img class="journey" '
        f'src="data:image/gif;base64,{gif_data}" '
        'alt="A professor continually learning about AI, '
        'teaching, and collaborating with students.">'
    )

else:
    image_html = ""

# --------------------------------------------------
# Welcome Page
# --------------------------------------------------

st.html(f"""
<div class="welcome-home">

    <h1>Welcome to MK316's Academic Hub</h1>

    {image_html}

    <div class="motto">
        In the age of AI, teaching begins with learning.
    </div>

    <div class="subtitle">
        A space to learn, share, and explore.
    </div>

</div>
""")
