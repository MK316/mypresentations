
import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Academic Presentation Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Custom HTML and CSS
# --------------------------------------------------
st.markdown("""
<style>

    .academic-home {
        max-width: 1100px;
        margin: 0 auto;
        font-family: "Inter", "Segoe UI", sans-serif;
    }

    .academic-home .hero {
        background: linear-gradient(
            120deg, #14283f 0%, #25435f 100%
        );
        padding: 48px 38px;
        border-radius: 12px;
        color: #ffffff;
        margin-bottom: 30px;
    }

    .academic-home .hero-label {
        font-size: 11px;
        letter-spacing: 3px;
        font-weight: 500;
        color: #bdcddd;
        margin-bottom: 22px;
    }

    .academic-home .gold-line {
        width: 48px;
        height: 3px;
        background: #c4a46c;
        margin-bottom: 20px;
    }

    .academic-home .hero-title {
        font-size: clamp(28px, 4vw, 44px);
        font-weight: 600;
        line-height: 1.2;
        letter-spacing: -1px;
        margin-bottom: 12px;
        color: #ffffff;
    }

    .academic-home .hero-subtitle {
        font-size: 16px;
        color: #d3dfeb;
        letter-spacing: 0.5px;
    }

    .academic-home .hero-motto {
        border-top: 1px solid rgba(255,255,255,0.2);
        margin-top: 26px;
        padding-top: 20px;
        font-size: 16px;
        font-style: italic;
        color: #edf2f7;
    }

    .academic-home .intro {
        padding: 5px 4px 20px 4px;
    }

    .academic-home .intro-title {
        font-size: 24px;
        font-weight: 600;
        margin-bottom: 12px;
    }

    .academic-home .intro-text {
        font-size: 15px;
        line-height: 1.85;
        opacity: 0.85;
    }

    .academic-home .resource-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 18px;
        margin: 10px 0 26px 0;
    }

    .academic-home .resource-card {
        background: #f3f6f9;
        border: 1px solid #e1e6ed;
        border-top: 3px solid #294d70;
        border-radius: 8px;
        padding: 24px 22px;
        transition: transform 0.2s ease,
                    box-shadow 0.2s ease;
    }

    .academic-home .resource-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 6px 16px rgba(20,40,63,0.08);
    }

    .academic-home .resource-number {
        font-size: 11px;
        letter-spacing: 2px;
        color: #8b744b;
        font-weight: 600;
        margin-bottom: 14px;
    }

    .academic-home .resource-icon {
        font-size: 26px;
        margin-bottom: 12px;
    }

    .academic-home .resource-title {
        font-size: 19px;
        font-weight: 600;
        color: #1d3854;
        margin-bottom: 10px;
    }

    .academic-home .resource-description {
        font-size: 14px;
        line-height: 1.7;
        color: #58697a;
    }

    .academic-home .navigation-note {
        border: 1px solid #a9b6c477;
        border-left: 3px solid #c4a46c;
        border-radius: 6px;
        padding: 18px 22px;
        font-size: 14px;
        line-height: 1.7;
        margin: 24px 0;
    }

    .academic-home .footer {
        border-top: 1px solid #a9b6c477;
        text-align: center;
        padding: 26px 10px 10px 10px;
        margin-top: 36px;
        font-size: 13px;
        line-height: 1.8;
        opacity: 0.8;
    }

    .academic-home .footer-motto {
        font-size: 10px;
        letter-spacing: 2px;
        margin-top: 14px;
    }

    @media (max-width: 700px) {
        .academic-home .resource-grid {
            grid-template-columns: 1fr;
        }

        .academic-home .hero {
            padding: 32px 24px;
        }
    }

</style>

<div class="academic-home">

<div class="hero">
    <div class="hero-label">
        ACADEMIC RESOURCES / FACULTY PORTAL
    </div>
    <div class="gold-line"></div>
    <div class="hero-title">
        Academic Presentation Hub
    </div>
    <div class="hero-subtitle">
        Workshops · Lectures · Academic Talks
    </div>
    <div class="hero-motto">
        Connecting knowledge, practice, and innovation.
    </div>
</div>

<div class="intro">
    <div class="intro-title">
        A Space for Academic Exchange
    </div>
    <div class="intro-text">
        This platform brings together presentation materials,
        workshop resources, and academic discussions to support
        professional learning, collaboration, and the exploration
        of new ideas in education.
    </div>
</div>

<div class="resource-grid">
    <div class="resource-card">
        <div class="resource-number">01 / SHARE</div>
        <div class="resource-icon">📊</div>
        <div class="resource-title">Presentations</div>
        <div class="resource-description">
            Academic talks, invited lectures,
            and conference presentations.
        </div>
    </div>
    <div class="resource-card">
        <div class="resource-number">02 / EXPLORE</div>
        <div class="resource-icon">💡</div>
        <div class="resource-title">Workshops</div>
        <div class="resource-description">
            Hands-on learning, interactive sessions,
            and professional development.
        </div>
    </div>
    <div class="resource-card">
        <div class="resource-number">03 / LEARN</div>
        <div class="resource-icon">📚</div>
        <div class="resource-title">Resources</div>
        <div class="resource-description">
            Selected materials and digital tools
            for continued learning.
        </div>
    </div>
</div>

<div class="navigation-note">
    <strong>Getting Started</strong><br>
    Select a session from the sidebar to access
    its presentation materials.
</div>

<div class="footer">
    <strong>Department of English Education</strong><br>
    Gyeongsang National University
    <div class="footer-motto">
        TEACHING · RESEARCH · ACADEMIC ENGAGEMENT
    </div>
</div>

</div>
""", unsafe_allow_html=True)
