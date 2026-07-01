import streamlit as st
import time

st.set_page_config(
    page_title="Hello World ✦",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&family=Fira+Code:wght@400;600&display=swap');

    /* ── Global reset & background ── */
    html, body, [data-testid="stAppViewContainer"] {
        background: #0a0a0f !important;
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="collapsedControl"],
    footer { display: none !important; }

    /* ── Animated mesh-gradient background ── */
    [data-testid="stAppViewContainer"]::before {
        content: '';
        position: fixed;
        inset: 0;
        background:
            radial-gradient(ellipse 80% 60% at 20% 20%, hsla(270,80%,40%,0.25) 0%, transparent 60%),
            radial-gradient(ellipse 60% 60% at 80% 80%, hsla(200,90%,40%,0.20) 0%, transparent 60%),
            radial-gradient(ellipse 50% 40% at 50% 50%, hsla(310,70%,35%,0.15) 0%, transparent 70%);
        animation: bgPulse 8s ease-in-out infinite alternate;
        pointer-events: none;
        z-index: 0;
    }

    @keyframes bgPulse {
        0%   { opacity: 0.6; transform: scale(1); }
        100% { opacity: 1;   transform: scale(1.05); }
    }

    /* ── Main content wrapper ── */
    [data-testid="stMainBlockContainer"] {
        position: relative;
        z-index: 1;
        padding-top: 4rem !important;
    }

    /* ── Hero card (glassmorphism) ── */
    .hero-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 28px;
        padding: 3.5rem 3rem 3rem;
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        box-shadow:
            0 0 0 1px rgba(255,255,255,0.06) inset,
            0 32px 80px rgba(0,0,0,0.6),
            0 0 80px rgba(130,80,255,0.12);
        text-align: center;
        animation: cardIn 0.8s cubic-bezier(0.22,1,0.36,1) both;
    }

    @keyframes cardIn {
        from { opacity: 0; transform: translateY(40px) scale(0.97); }
        to   { opacity: 1; transform: translateY(0)   scale(1); }
    }

    /* ── Badge ── */
    .badge {
        display: inline-block;
        font-family: 'Fira Code', monospace;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: hsl(270,80%,75%);
        background: rgba(130,80,255,0.15);
        border: 1px solid rgba(130,80,255,0.35);
        border-radius: 100px;
        padding: 0.35rem 1rem;
        margin-bottom: 1.6rem;
        animation: fadeSlideDown 0.6s 0.15s ease both;
    }

    @keyframes fadeSlideDown {
        from { opacity: 0; transform: translateY(-12px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    /* ── Hero heading ── */
    .hero-title {
        font-size: clamp(3rem, 8vw, 5.5rem);
        font-weight: 900;
        line-height: 1.05;
        letter-spacing: -0.03em;
        background: linear-gradient(135deg,
            #ffffff 0%,
            hsl(270,80%,80%) 40%,
            hsl(200,90%,70%) 70%,
            #ffffff 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradientShift 4s ease infinite, fadeUp 0.7s 0.25s ease both;
        margin-bottom: 0.6rem;
    }

    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50%       { background-position: 100% 50%; }
    }

    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(20px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    /* ── Subheading ── */
    .hero-sub {
        font-size: 1.1rem;
        font-weight: 300;
        color: rgba(255,255,255,0.55);
        letter-spacing: 0.01em;
        margin-bottom: 2.4rem;
        animation: fadeUp 0.7s 0.4s ease both;
    }

    /* ── Divider ── */
    .divider {
        width: 60px;
        height: 2px;
        background: linear-gradient(90deg, hsl(270,80%,65%), hsl(200,90%,60%));
        border-radius: 2px;
        margin: 0 auto 2.4rem;
        animation: expandWidth 0.8s 0.5s ease both;
    }

    @keyframes expandWidth {
        from { width: 0; opacity: 0; }
        to   { width: 60px; opacity: 1; }
    }

    /* ── Stat chips row ── */
    .chips {
        display: flex;
        justify-content: center;
        gap: 0.8rem;
        flex-wrap: wrap;
        margin-bottom: 2.4rem;
        animation: fadeUp 0.7s 0.55s ease both;
    }

    .chip {
        font-family: 'Fira Code', monospace;
        font-size: 0.78rem;
        color: rgba(255,255,255,0.7);
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 100px;
        padding: 0.4rem 0.95rem;
    }

    /* ── CTA button ── */
    .cta-btn {
        display: inline-block;
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        font-size: 0.95rem;
        color: #ffffff;
        background: linear-gradient(135deg, hsl(270,80%,55%), hsl(200,90%,50%));
        border: none;
        border-radius: 14px;
        padding: 0.85rem 2.4rem;
        cursor: pointer;
        text-decoration: none;
        box-shadow: 0 8px 32px rgba(130,80,255,0.35);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
        animation: fadeUp 0.7s 0.7s ease both;
    }

    .cta-btn:hover {
        transform: translateY(-3px) scale(1.03);
        box-shadow: 0 14px 40px rgba(130,80,255,0.50);
    }

    /* ── Floating orbs ── */
    .orb {
        position: fixed;
        border-radius: 50%;
        filter: blur(80px);
        pointer-events: none;
        z-index: 0;
        animation: orbFloat 10s ease-in-out infinite alternate;
    }

    .orb-1 {
        width: 340px; height: 340px;
        background: hsla(270,80%,50%,0.18);
        top: -80px; left: -80px;
        animation-duration: 12s;
    }

    .orb-2 {
        width: 260px; height: 260px;
        background: hsla(200,90%,50%,0.15);
        bottom: -60px; right: -60px;
        animation-duration: 9s;
        animation-delay: -3s;
    }

    .orb-3 {
        width: 180px; height: 180px;
        background: hsla(310,70%,55%,0.12);
        top: 40%; left: 70%;
        animation-duration: 14s;
        animation-delay: -6s;
    }

    @keyframes orbFloat {
        from { transform: translate(0, 0) scale(1); }
        to   { transform: translate(30px, 20px) scale(1.12); }
    }

    /* ── Footer note ── */
    .footer-note {
        margin-top: 2rem;
        font-size: 0.75rem;
        color: rgba(255,255,255,0.22);
        font-family: 'Fira Code', monospace;
        letter-spacing: 0.05em;
        text-align: center;
        animation: fadeUp 0.7s 0.9s ease both;
    }

    /* ── Hide streamlit elements ── */
    #MainMenu { visibility: hidden; }
    </style>

    <!-- Floating orbs -->
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="orb orb-3"></div>
    """,
    unsafe_allow_html=True,
)

# ── Hero card ────────────────────────────────────────────────────────────────
st.markdown(
    """


    <p class="footer-note">crafted with ♥ · hello_world v1.0.0</p>
    """,
    unsafe_allow_html=True,
)
