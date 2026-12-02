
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
# HTML and CSS
# --------------------------------------------------

html = """
<style>

    .academic-home {
        max-width: 1100px;
        margin: 0 auto;
        font-family: "Inter", "Segoe UI", sans-serif;
    }

    .academic-home * {
        box-sizing: border-box;
    }

    /* Hero section */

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

    /* Introduction */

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

    /* Navigation cards */

    .academic-home .resource-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 18px;
        margin: 10px 0 26px 0;
        align-items: stretch;
    }

    .academic-home a.resource-card {
        display: flex;
        flex-direction: column;
        min-width: 0;
        min-height: 280px;
        background: #f3f6f9;
        border: 1px solid #e1e6ed;
        border-top: 3px solid #294d70;
        border-radius: 8px;
        padding: 24px 22px;
        text-decoration: none !important;
        color: #1d3854 !important;
        cursor: pointer;
        transition: transform 0.2s ease,
                    box-shadow 0.2s ease,
                    background 0.2s ease,
                    border-color 0.2s ease;
    }

    .academic-home a.resource-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 6px 16px rgba(20,40,63,0.12);
        background: #eaf0f6;
        border-top-color: #c4a46c;
        text-decoration: none !important;
    }

    .academic-home a.resource-card:focus-visible {
        outline: 3px solid #c4a46c;
        outline-offset: 3px;
    }

    .academic-home .resource-number {
        display: block;
        font-size: 11px;
        letter-spacing: 2px;
        color: #8b744b;
        font-weight: 600;
        margin-bottom: 14px;
    }

    .academic-home .resource-icon {
        display: block;
        font-size: 26px;
        margin-bottom: 12px;
    }

    .academic-home .resource-title {
        display: block;
        font-size: 19px;
        font-weight: 600;
        color: #1d3854;
        margin-bottom: 10px;
    }

    .academic-home .resource-description {
        display: block;
        font-size: 14px;
        line-height: 1.7;
        color: #58697a;
        flex-grow: 1;
        padding-bottom: 22px;
    }

    /* Navigation text and arrow */

    .academic-home .resource-link {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        border-top: 1px solid #dce3eb;
        margin-top: auto;
        padding-top: 15px;
        font-size: 12px;
        font-weight: 600;
        color: #294d70;
    }

    .academic-home .resource-arrow {
        display: inline-block;
        font-size: 22px;
        transition: transform 0.2s ease;
    }

    .academic-home .resource-card:hover .resource-arrow {
        transform: translateX(5px);
    }

    /* Navigation guide */

    .academic-home .navigation-note {
        border: 1px solid #a9b6c477;
        border-left: 3px solid #c4a46c;
        border-radius: 6px;
        padding: 18px 22px;
        font-size: 14px;
        line-height: 1.7;
        margin: 24px 0;
    }

    /* Footer */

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

    /* Responsive design */

    @media (max-width: 700px) {

        .academic-home .resource-grid {
            grid-template-columns: 1fr;
        }

        .academic-home a.resource-card {
            min-height: 230px;
        }

        .academic-home .hero {
            padding: 32px 24px;
        }

    }

</style>

<div class="academic-home">

    <!-- Hero section -->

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

    <!-- Introduction -->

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

    <!-- Navigation cards -->

    <div class="resource-grid">

        <a class="resource-card" href="./Presentations" target="_self">
            <span class="resource-number">01 / SHARE</span>
            <span class="resource-icon">📊</span>
            <span class="resource-title">Presentations</span>
            <span class="resource-description">
                Academic talks, invited lectures,
                and conference presentations.
            </span>
            <span class="resource-link">
                <span>Explore presentations</span>
                <span class="resource-arrow">→</span>
            </span>
        </a>

        <a class="resource-card" href="./Workshops" target="_self">
            <span class="resource-number">02 / EXPLORE</span>
            <span class="resource-icon">💡</span>
            <span class="resource-title">Workshops</span>
            <span class="resource-description">
                Hands-on learning, interactive sessions,
                and professional development.
            </span>
            <span class="resource-link">
                <span>Explore workshops</span>
                <span class="resource-arrow">→</span>
            </span>
        </a>

        <a class="resource-card" href="./Resources" target="_self">
            <span class="resource-number">03 / LEARN</span>
            <span class="resource-icon">📚</span>
            <span class="resource-title">Resources</span>
            <span class="resource-description">
                Selected materials and digital tools
                for continued learning.
            </span>
            <span class="resource-link">
                <span>Explore resources</span>
                <span class="resource-arrow">→</span>
            </span>
        </a>

    </div>

    <!-- Navigation guide -->

    <div class="navigation-note">
        <strong>Getting Started</strong><br>
        Select a category above or use the sidebar
        to explore academic materials.
    </div>

    <!-- Footer -->

    <div class="footer">
        <strong>Department of English Education</strong><br>
        Gyeongsang National University

        <div class="footer-motto">
            TEACHING · RESEARCH · ACADEMIC ENGAGEMENT
        </div>
    </div>

</div>
"""

# --------------------------------------------------
# Render HTML directly (without Markdown parsing)
# --------------------------------------------------

st.html(html)
