import streamlit as st
import requests
from streamlit_lottie import st_lottie

# Page configuration
st.set_title = "Power Calculator"
st.set_page_config(
    page_title="Power Calculator",
    page_icon="⚡",
    layout="centered"
)

# Robust helper function to handle network/JSON errors safely
def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None

# Working direct CDN URL for the Lottie graphic
animation_url = "https://lottiefiles.com"
lottie_math = load_lottieurl(animation_url)

# HIGH-CONTRAST CSS: Frosted glass cards and ultra-bright typography
st.markdown("""
    <style>
    /* Dark animated background loop */
    .stAppViewContainer {
        background: linear-gradient(135deg, #0f172a, #1e1b4b, #311042, #0f172a);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Crisp text colors for headers */
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: #F8FAFC !important; /* Pure off-white */
        text-align: center;
        margin-bottom: 0.5rem;
        text-shadow: 0px 4px 12px rgba(0, 0, 0, 0.7);
    }
    .subtitle {
        font-size: 1.1rem;
        color: #CBD5E1 !important; /* Light silver */
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 0px 2px 6px rgba(0, 0, 0, 0.5);
    }

    /* Frosted glass container to isolate text from background animation */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.07) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 16px !important;
        padding: 20px !important;
    }

    /* Force all form labels and metrics to be bright white */
    label, .stMetric label, p, h3 {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    
    /* Make metric numeric values bright neon cyan for ultimate legibility */
    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown('<div class="main-title">⚡ Power Calculator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Compute numerical powers instantly with high-contrast UI layouts.</div>', unsafe_allow_html=True)

# Render vector graphic animation safely if available
if lottie_math:
    st_lottie(lottie_math, speed=1, height=160, key="math_anim")

# Input Configuration Card
with st.container(border=True):
    st.subheader("🔢 Input Configuration")
    n = st.number_input("Choose an integer to calculate:", value=1, step=1)

st.write("") 

# Results Panel Card
with st.container(border=True):
    st.subheader("📊 Calculated Results")
    
    with st.spinner("Computing values..."):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(label="Square (x²)", value=f"{n ** 2:,}")
        
        with col2:
            st.metric(label="Cube (x³)", value=f"{n ** 3:,}")
        
        with col3:
            st.metric(label="Fifth Power (x⁵)", value=f"{n ** 5:,}")

st.write("")
st.info(f"💡 Fun Fact: The growth rate from square to fifth power for {n} is a factor of {1 if n==0 else (n**3):,}x!")
