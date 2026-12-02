
import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="MK316's Academic Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------

st.html("""
<style>

    .academic-home {
        max-width: 1100px;
        margin: 0 auto;
        font-family: "Inter", "Segoe UI", sans-serif;
    }

    .academic-home * {
        box-sizing: border-box;
    }

    /* ==========================================
       Hero section
       ========================================== */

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

    /* ==========================================
       Introduction
       ========================================== */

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

    /* ==========================================
       Color Themes
       ========================================== */

    /* Presentations: Deep Navy */

    .st-key-academic_presentations {
        --card-bg: #f3f6f9;
        --card-hover: #eaf0f6;
        --card-border: #dce3eb;
        --card-accent: #294d70;
        --card-title: #1d3854;
        --card-text: #58697a;
        --card-label: #8b744b;
        --link-hover: #dce6ef;
    }

    /* Workshops: Burnt Orange */

    .st-key-academic_workshops {
        --card-bg: #fdf5ed;
        --card-hover: #faecdf;
        --card-border: #eaded3;
        --card-accent: #b65b24;
        --card-title: #91451e;
        --card-text: #79685c;
        --card-label: #b65b24;
        --link-hover: #f3dfcc;
    }

    /* Resources: Deep Green */

    .st-key-academic_resources {
        --card-bg: #edf5f0;
        --card-hover: #e4efe8;
        --card-border: #d7e5dd;
        --card-accent: #376b5e;
        --card-title: #204b40;
        --card-text: #506b60;
        --card-label: #376b5e;
        --link-hover: #d5e8dc;
    }

    /* Digital Classroom: Deep Burgundy */

    .st-key-academic_classroom {
        --card-bg: #faf0f2;
        --card-hover: #f4e3e8;
        --card-border: #e8d6db;
        --card-accent: #87354a;
        --card-title: #641f32;
        --card-text: #73535c;
        --card-label: #87354a;
        --link-hover: #efd9e0;
        margin-bottom: 20px;
    }

    .st-key-academic_classroom .academic-card {
        min-height: 0;
    }

    /* ==========================================
       Navigation card containers
       ========================================== */

    .st-key-academic_presentations,
    .st-key-academic_workshops,
    .st-key-academic_resources,
    .st-key-academic_classroom {
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-top: 4px solid var(--card-accent);
        border-radius: 8px;
        padding: 22px 20px 16px 20px;
        transition: transform 0.2s ease,
                    box-shadow 0.2s ease,
                    background 0.2s ease;
    }

    .st-key-academic_presentations:hover,
    .st-key-academic_workshops:hover,
    .st-key-academic_resources:hover,
    .st-key-academic_classroom:hover {
        transform: translateY(-4px);
        box-shadow: 0 6px 16px rgba(20,40,63,0.10);
        background: var(--card-hover);
    }

    /* ==========================================
       Navigation card contents
       ========================================== */

    .academic-card {
        font-family: "Inter", "Segoe UI", sans-serif;
        min-height: 205px;
        display: flex;
        flex-direction: column;
    }

    .academic-card .resource-number {
        font-size: 11px;
        letter-spacing: 2px;
        color: var(--card-label);
        font-weight: 600;
        margin-bottom: 14px;
    }

    .academic-card .resource-icon {
        font-size: 28px;
        margin-bottom: 12px;
    }

    .academic-card .resource-title {
        font-size: 19px;
        font-weight: 600;
        color: var(--card-title);
        margin-bottom: 10px;
    }

    .academic-card .resource-description {
        font-size: 14px;
        line-height: 1.7;
        color: var(--card-text);
        padding-bottom: 18px;
        flex-grow: 1;
    }

    .academic-card .resource-divider {
        height: 1px;
        background: var(--card-border);
        margin-top: auto;
        margin-bottom: 4px;
    }

    /* ==========================================
       Native Streamlit page links
       ========================================== */

    .st-key-academic_presentations [data-testid="stPageLink"] a,
    .st-key-academic_workshops [data-testid="stPageLink"] a,
    .st-key-academic_resources [data-testid="stPageLink"] a,
    .st-key-academic_classroom [data-testid="stPageLink"] a {
        background: transparent;
        color: var(--card-accent) !important;
        font-size: 13px;
        font-weight: 600;
        border-radius: 5px;
        padding: 10px 8px;
        text-decoration: none !important;
        transition: background 0.2s ease;
    }

    .st-key-academic_presentations [data-testid="stPageLink"] a p,
    .st-key-academic_workshops [data-testid="stPageLink"] a p,
    .st-key-academic_resources [data-testid="stPageLink"] a p,
    .st-key-academic_classroom [data-testid="stPageLink"] a p {
        color: var(--card-accent) !important;
        font-weight: 600;
        font-size: 13px;
    }

    .st-key-academic_presentations [data-testid="stPageLink"] a:hover,
    .st-key-academic_workshops [data-testid="stPageLink"] a:hover,
    .st-key-academic_resources [data-testid="stPageLink"] a:hover,
    .st-key-academic_classroom [data-testid="stPageLink"] a:hover {
        background: var(--link-hover);
        color: var(--card-title) !important;
    }

    /* ==========================================
       Navigation guide
       ========================================== */

    .academic-home .navigation-note {
        border: 1px solid #a9b6c477;
        border-left: 3px solid #c4a46c;
        border-radius: 6px;
        padding: 18px 22px;
        font-size: 14px;
        line-height: 1.7;
        margin: 24px 0;
    }

    /* ==========================================
       Footer
       ========================================== */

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

    /* ==========================================
       Responsive design
       ========================================== */

    @media (max-width: 700px) {

        .academic-home .hero {
            padding: 32px 24px;
        }

        .academic-card {
            min-height: 160px;
        }

    }

</style>
""")

# --------------------------------------------------
# Hero Section and Introduction
# --------------------------------------------------

st.html("""
<div class="academic-home">

    <div class="hero">

        <div class="hero-label">
            ACADEMIC RESOURCES / FACULTY PORTAL
        </div>

        <div class="gold-line"></div>

        <div class="hero-title">
            MK316's Academic Hub
        </div>

        <div class="hero-subtitle">
            Teaching · Research · Academic Engagement
        </div>

        <div class="hero-motto">
            Connecting knowledge, practice, and innovation.
        </div>

    </div>

    <div class="intro">

        <div class="intro-title">
            A Space to Learn, Share, and Explore
        </div>

        <div class="intro-text">
            This platform brings together digital classrooms, academic
            presentations, workshops, and educational resources to support
            teaching, learning, professional development, and academic exchange.
        </div>

    </div>

</div>
""")

# --------------------------------------------------
# Navigation Menu Information
# --------------------------------------------------

MENUS = [
    {
        "key": "academic_presentations",
        "number": "01 / SHARE",
        "icon": "📊",
        "title": "Presentations",
        "description": (
            "Academic talks, invited lectures, "
            "and conference presentations."
        ),
        "label": "Explore presentations →",
        "page": "pages/02💧_Presentations.py",
    },
    {
        "key": "academic_workshops",
        "number": "02 / EXPLORE",
        "icon": "💡",
        "title": "Workshops",
        "description": (
            "Hands-on learning, interactive sessions, "
            "and professional development."
        ),
        "label": "Explore workshops →",
        "page": "pages/03💧_Workshops.py",
    },
    {
        "key": "academic_resources",
        "number": "03 / LEARN",
        "icon": "📚",
        "title": "Resources",
        "description": (
            "Selected materials and digital tools "
            "for continued learning."
        ),
        "label": "Explore resources →",
        "page": "pages/01💧_Resources.py",
    },
]

# --------------------------------------------------
# Navigation Cards
# --------------------------------------------------

CLASSROOM_MENU = {
    "key": "academic_classroom",
    "number": "TEACHING & LEARNING",
    "icon": "🌱",
    "title": "Digital Classroom",
    "description": (
        "Access course websites, learning activities, "
        "and materials by semester."
    ),
    "label": "Enter Digital Classroom →",
    "page": "pages/04🌱_Digital_Classroom.py",
}


def render_card(menu):
    with st.container(
        key=menu["key"],
        border=False
    ):

        st.html(f"""
        <div class="academic-card">

            <div class="resource-number">
                {menu["number"]}
            </div>

            <div class="resource-icon">
                {menu["icon"]}
            </div>

            <div class="resource-title">
                {menu["title"]}
            </div>

            <div class="resource-description">
                {menu["description"]}
            </div>

            <div class="resource-divider"></div>

        </div>
        """)

        # Native Streamlit navigation
        # No browser-level refresh

        st.page_link(
            menu["page"],
            label=menu["label"],
            use_container_width=True
        )


# Featured classroom — full-width, above the archive cards.
render_card(CLASSROOM_MENU)

cols = st.columns(3, gap="medium")
for col, menu in zip(cols, MENUS):
    with col:
        render_card(menu)

# --------------------------------------------------
# Navigation Guide and Footer
# --------------------------------------------------

st.html("""
<div class="academic-home">

    <div class="navigation-note">

        <strong>Getting Started</strong><br>

        Enter the Digital Classroom to access your courses,
        or explore other academic materials using the cards above
        or the sidebar.

    </div>

    <div class="footer">
        m i r a n k i m @ g n u . a c . k r<br>
        
        <strong>Dept. of English Education</strong><br>

        Gyeongsang National University
        

        <div class="footer-motto">
            TEACHING · RESEARCH · ACADEMIC ENGAGEMENT
        </div>

    </div>

</div>
""")
