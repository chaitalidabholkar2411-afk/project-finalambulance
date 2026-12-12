import streamlit as st
import pandas as pd

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Smart Ambulance AI System",
    page_icon="🚑",
    layout="wide"
)

# =====================================================
# DESIGN TOKENS (dark neutral, ambulance livery)
# -----------------------------------------------------
# bg        #14181C  page background (charcoal)
# panel     #1C2127  main panel
# card      #252B32  inputs / metric cards
# ink       #E6E9EC  main text (soft light grey, not pure white)
# muted     #A3ADB7  secondary text
# line      #3A434C  borders
# stripe    #C0463A  muted ambulance red
# slate     #7C97B1  calm blue-grey accent
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Condensed:wght@600;700&display=swap');

:root {
    --bg: #14181C;
    --panel: #1C2127;
    --card: #252B32;
    --card-hover: #2E353D;
    --ink: #E6E9EC;
    --muted: #A3ADB7;
    --line: #3A434C;
    --stripe: #C0463A;
    --stripe-dark: #A53A2F;
    --slate: #7C97B1;
}

/* ---------- Base ---------- */
html, body, .stApp {
    font-family: 'Barlow', 'Segoe UI', sans-serif;
}

.stApp {
    color: var(--ink);
    background-color: var(--bg);
    background-image:
        /* 1. faint medical-cross pattern */
        url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='96' height='96' viewBox='0 0 96 96'><path d='M48 39v18M39 48h18' stroke='%23ffffff' stroke-opacity='0.045' stroke-width='3' stroke-linecap='round' fill='none'/></svg>"),
        /* 2. soft grey-blue light from the top (not shiny) */
        radial-gradient(ellipse 80% 55% at 50% 0%, rgba(124,151,177,0.14) 0%, transparent 70%),
        /* 3. dark vignette on the edges */
        radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,0.45) 100%),
        /* 4. base charcoal gradient */
        linear-gradient(180deg, #1A2026 0%, #14181C 55%, #101316 100%);
    background-attachment: fixed;
}

/* Ambulance stripe fixed at the very top of the screen */
.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 8px;
    background: linear-gradient(
        to bottom,
        var(--stripe) 0,
        var(--stripe) 5px,
        var(--panel) 5px,
        var(--panel) 6px,
        var(--slate) 6px,
        var(--slate) 8px
    );
    z-index: 100;
    pointer-events: none;
}

header[data-testid="stHeader"] {
    background: transparent;
}
header[data-testid="stHeader"] * {
    color: var(--muted) !important;
}

/* ---------- Main container ---------- */
.block-container {
    max-width: 1150px;
    padding: 2.2rem 2.4rem 2rem 2.4rem;
    margin-top: 2.2rem;
    background: rgba(28, 33, 39, 0.94);
    border: 1px solid var(--line);
    border-top: 10px solid var(--stripe);
    border-radius: 6px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.35);
}

/* ---------- Text visibility (everything light on dark) ---------- */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: var(--ink);
}

h1 {
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 700 !important;
    font-size: 3.2rem !important;
    color: var(--ink) !important;
    letter-spacing: 0.3px;
    padding-bottom: 0.2rem !important;
}

h2, h3, h4 {
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 600 !important;
    color: var(--ink) !important;
    letter-spacing: 0.2px;
}

h2 { font-size: 2rem !important; }

.subtitle {
    font-size: 1.1rem;
    color: var(--muted) !important;
    margin: 0 0 1.2rem 0;
}

/* Double stripe under header, like an ambulance side */
.stripe-divider {
    height: 6px;
    background: var(--stripe);
    border-radius: 2px;
    margin-bottom: 4px;
}
.stripe-divider-thin {
    height: 2px;
    background: var(--slate);
    border-radius: 2px;
    margin-bottom: 1.6rem;
}

/* ---------- Tabs ---------- */
div[data-baseweb="tab-list"] {
    gap: 0.5rem;
    border-bottom: 1px solid var(--line);
    background: transparent;
}

button[data-baseweb="tab"] {
    font-family: 'Barlow', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    background: transparent;
}
button[data-baseweb="tab"] p,
button[data-baseweb="tab"] span {
    color: var(--muted) !important;
}
button[data-baseweb="tab"][aria-selected="true"] p,
button[data-baseweb="tab"][aria-selected="true"] span {
    color: var(--ink) !important;
}
button[data-baseweb="tab"]:hover {
    background: var(--card) !important;
}

div[data-baseweb="tab-highlight"] {
    background-color: var(--stripe) !important;
    height: 3px !important;
}
div[data-baseweb="tab-border"] {
    background-color: var(--line) !important;
}

/* ---------- Inputs ---------- */
div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="select"] > div {
    background: var(--card) !important;
    border: 1px solid var(--line) !important;
    border-radius: 4px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input,
div[data-baseweb="select"] div,
div[data-baseweb="select"] span {
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
}

div[data-baseweb="select"] svg {
    fill: var(--muted) !important;
}

div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"] > div:focus-within {
    border-color: var(--slate) !important;
}

/* Number input +/- buttons */
[data-testid="stNumberInput"] button {
    background: var(--card-hover) !important;
    border: none !important;
}
[data-testid="stNumberInput"] button svg {
    fill: var(--ink) !important;
    color: var(--ink) !important;
}

/* Dropdown list */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] div[role="listbox"] {
    background: var(--card) !important;
    border-radius: 4px;
}
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li * {
    color: var(--ink) !important;
    background: transparent;
}
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] li[aria-selected="true"] {
    background: var(--card-hover) !important;
}

/* Sliders */
div[data-baseweb="slider"] div[role="slider"] {
    background: var(--stripe) !important;
    border-color: var(--stripe) !important;
}
[data-testid="stSliderThumbValue"],
[data-testid="stSliderThumbValue"] *,
[data-testid="stTickBarMin"],
[data-testid="stTickBarMax"] {
    color: var(--ink) !important;
}

/* ---------- Buttons ---------- */
.stButton > button {
    width: 100%;
    background: var(--stripe);
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 0.7rem 1.2rem;
    font-family: 'Barlow', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    transition: background 0.2s ease;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background: var(--stripe-dark);
    border: none;
    color: #FFFFFF;
}

.stButton > button:focus-visible {
    outline: 3px solid var(--slate);
    outline-offset: 2px;
}

/* ---------- Metrics ---------- */
div[data-testid="stMetric"],
div[data-testid="metric-container"] {
    background: var(--card);
    border: 1px solid var(--line);
    border-left: 5px solid var(--slate);
    border-radius: 4px;
    padding: 1rem 1.2rem;
}

div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-weight: 500;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: var(--ink) !important;
    font-family: 'Barlow Condensed', sans-serif;
    font-weight: 700;
}

/* ---------- Alerts (info / error boxes) ---------- */
div[data-testid="stAlert"] {
    background: var(--card);
    border: 1px solid var(--line);
    border-left: 5px solid var(--slate);
    border-radius: 4px;
}
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div {
    color: var(--ink) !important;
}

/* ---------- Status cards (demand / risk level) ---------- */
.status-card {
    background: var(--card);
    border: 1px solid var(--line);
    border-left: 8px solid var(--slate);
    border-radius: 4px;
    padding: 1rem 1.3rem;
    margin: 0.6rem 0 1rem 0;
    font-size: 1.15rem;
    font-weight: 600;
    color: var(--ink);
}
.status-high   { border-left-color: #D9544A; }
.status-medium { border-left-color: #D49A3A; }
.status-low    { border-left-color: #4F9B76; }

/* ---------- Dataframe ---------- */
[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 4px;
    overflow: hidden;
}

/* ---------- Footer ---------- */
.footer {
    margin-top: 2.5rem;
    padding: 1.2rem 1.4rem;
    background: var(--card);
    border: 1px solid var(--line);
    border-top: 4px solid var(--stripe);
    border-radius: 4px;
}
.footer-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.4rem;
    font-weight: 600;
    color: var(--ink);
    margin: 0;
}
.footer-text {
    color: var(--muted) !important;
    margin: 0.2rem 0 0 0;
    font-size: 0.95rem;
}

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-thumb { background: #4A545E; border-radius: 6px; }

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
    .block-container { padding: 1.2rem 1rem; }
    h1 { font-size: 2.2rem !important; }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPERS
# =====================================================
def status_card(message, level):
    """Show a neutral status card. level: 'high', 'medium' or 'low'."""
    st.markdown(
        f"<div class='status-card status-{level}'>{message}</div>",
        unsafe_allow_html=True
    )


@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    data.columns = data.columns.str.strip()
    return data


# =====================================================
# LOAD DATASET
# =====================================================
DATA_PATH = "notebook/ambulance_updated_dataset (3).csv"

try:
    df = load_data(DATA_PATH)
except FileNotFoundError:
    df = None

# =====================================================
# HEADER
# =====================================================
st.title("🚑 Smart Ambulance AI System")

st.markdown(
    "<p class='subtitle'>AI powered emergency response and resource allocation dashboard</p>"
    "<div class='stripe-divider'></div>"
    "<div class='stripe-divider-thin'></div>",
    unsafe_allow_html=True
)

# =====================================================
# TABS
# =====================================================
tab1, tab2, tab3 = st.tabs([
    "📊 Demand Prediction",
    "🚨 Allocation",
    "📍 Emergency Insights"
])

# =====================================================
# TAB 1 - DEMAND PREDICTION
# =====================================================
with tab1:

    st.header("📊 Ambulance Demand Prediction")

    col1, col2 = st.columns(2, gap="large")

    with col1:

        latitude = st.number_input(
            "📍 Latitude",
            value=19.07,
            format="%.2f"
        )

        longitude = st.number_input(
            "📍 Longitude",
            value=72.87,
            format="%.2f"
        )

        hour = st.slider(
            "🕒 Hour",
            0, 23, 12
        )

        traffic = st.selectbox(
            "🚦 Traffic Level",
            ["Low", "Medium", "High"]
        )

    with col2:

        temp = st.slider(
            "🌡️ Temperature",
            10, 50, 30
        )

        rain = st.selectbox(
            "🌧️ Rain Status",
            ["No", "Yes"]
        )

        emergency = st.selectbox(
            "🚨 Emergency Type",
            ["Accident", "Heart Attack", "Fire", "Other"]
        )

        day_name = st.selectbox(
            "📅 Day",
            [
                "Monday", "Tuesday",
                "Wednesday", "Thursday",
                "Friday", "Saturday",
                "Sunday"
            ]
        )

    # ---------- Logic ----------
    traffic_map = {
        "Low": 5,
        "Medium": 10,
        "High": 20
    }

    rain_map = {
        "No": 0,
        "Yes": 15
    }

    emergency_map = {
        "Accident": 15,
        "Heart Attack": 25,
        "Fire": 30,
        "Other": 5
    }

    day_map = {
        "Monday": 5,
        "Tuesday": 5,
        "Wednesday": 5,
        "Thursday": 5,
        "Friday": 10,
        "Saturday": 15,
        "Sunday": 15
    }

    st.write("")

    # ---------- Predict button ----------
    if st.button("🔍 Predict Ambulance Demand"):

        score = (
            hour +
            traffic_map[traffic] +
            temp +
            rain_map[rain] +
            emergency_map[emergency] +
            day_map[day_name]
        )

        st.subheader("🚑 Prediction Result")

        st.info(
            f"📍 Location: {latitude}, {longitude}"
        )

        if score > 120:
            status_card("🔴 HIGH Ambulance Demand Expected", "high")

        elif score > 80:
            status_card("🟡 MEDIUM Ambulance Demand Expected", "medium")

        else:
            status_card("🟢 LOW Ambulance Demand Expected", "low")

        st.metric(
            "📊 Demand Score",
            score
        )

# =====================================================
# TAB 2 - ALLOCATION
# =====================================================
with tab2:

    st.header("🚨 Smart Allocation System")

    col1, col2 = st.columns(2, gap="large")

    with col1:

        priority = st.selectbox(
            "⚡ Priority Level",
            ["Low", "Medium", "High"]
        )

    with col2:

        traffic2 = st.selectbox(
            "🚦 Traffic Condition",
            ["Low", "Medium", "High"]
        )

    st.write("")

    if st.button("🚑 Allocate Ambulance"):

        base_ambulance = {
            "Low": 1,
            "Medium": 2,
            "High": 4
        }

        traffic_delay = {
            "Low": 5,
            "Medium": 10,
            "High": 20
        }

        st.subheader("🚨 Allocation Result")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "🚑 Ambulances",
            base_ambulance[priority]
        )

        c2.metric(
            "⏱️ Response Time",
            f"{10 + traffic_delay[traffic2]} mins"
        )

        c3.metric(
            "🚦 Traffic",
            traffic2
        )

        c4.metric(
            "⚡ Priority",
            priority
        )

# =====================================================
# TAB 3 - EMERGENCY INSIGHTS
# =====================================================
with tab3:

    st.header("📍 Emergency Insights Dashboard")

    if df is None:

        st.error(
            f"Dataset not found at '{DATA_PATH}'. "
            "Check the file path and reload the app."
        )

    else:

        emergency_selected = st.selectbox(
            "🚨 Select Emergency Type",
            df['emergency_type'].unique()
        )

        st.write("")

        if st.button("📈 Analyze Emergency Data"):

            data = df[
                df['emergency_type']
                == emergency_selected
            ]

            total_cases = len(data)

            avg_temp = data[
                'temperature'
            ].mean()

            col1, col2 = st.columns(2)

            col1.metric(
                "📌 Total Cases",
                total_cases
            )

            col2.metric(
                "🌡️ Avg Temperature",
                round(avg_temp, 2)
            )

            if avg_temp > 30:
                status_card("⚠️ High Risk Zone Detected", "medium")

            else:
                status_card("✅ Normal Risk Zone", "low")

            st.subheader(
                "📋 Sample Emergency Records"
            )

            st.dataframe(
                data.head(10),
                use_container_width=True
            )

# =====================================================
# FOOTER
# =====================================================
st.markdown("""
<div class="footer">
    <p class="footer-title">🚑 Smart Ambulance Emergency Management System</p>
    <p class="footer-text">AI based emergency prediction and resource allocation</p>
</div>
""", unsafe_allow_html=True)