# ============================================================
# GLOBAL ECONOMY INDICATORS
# MODERN DARK ECONOMIC INTELLIGENCE DASHBOARD
# ============================================================

import os
import textwrap
import html

import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Global Economy | Economic Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# 2. CONSTANTS
# ============================================================

DATA_PATH = os.path.join(
    "data",
    "global_economy_cleaned.csv"
)

GDP_COL = "Gross Domestic Product (GDP)"
GNI_COL = "Gross National Income(GNI) in USD"
POPULATION_COL = "Population"
GNI_PER_CAPITA_COL = "Per capita GNI"

SECTOR_COLUMNS = {
    "Agriculture": "Agriculture, hunting, forestry, fishing (ISIC A-B)",
    "Construction": "Construction (ISIC F)",
    "Mining, Manufacturing & Utilities": "Mining, Manufacturing, Utilities (ISIC C-E)",
    "Other Activities": "Other Activities (ISIC J-P)",
    "Transport & Communication": "Transport, storage and communication (ISIC I)",
    "Wholesale & Retail Trade": "Wholesale, retail trade, restaurants and hotels (ISIC G-H)"
}

# Original brand colors
NAVY = "#14243A"
BLUE = "#315D9B"
ACCENT = "#5688D8"
TEAL = "#36A6A0"
GOLD = "#D5A64A"

# Dark dashboard surfaces
BACKGROUND = "#101A2B"
CARD_BACKGROUND = "#172840"
CARD_SECONDARY = "#1C304B"
BORDER_COLOR = "#2B405D"

# Typography
TEXT_COLOR = "#EAF0F8"
MUTED_COLOR = "#A7B5C8"
CHART_GRID = "rgba(180, 200, 225, 0.13)"

# ============================================================
# 3. UNIVERSAL HTML RENDER FUNCTION
# ============================================================

def render_html(content):
    """
    Render all custom HTML through Streamlit's HTML renderer.

    IMPORTANT:
    Never use st.markdown() directly for custom HTML.
    st.html() prevents indented HTML from appearing as code.
    """

    cleaned = textwrap.dedent(str(content)).strip()

    if hasattr(st, "html"):
        st.html(cleaned)

    else:
        # Compatibility fallback for older Streamlit.
        # Remove line indentation to avoid Markdown code blocks.
        cleaned = "\n".join(
            line.lstrip()
            for line in cleaned.splitlines()
            if line.strip()
        )

        st.markdown(
            cleaned,
            unsafe_allow_html=True
        )

# ============================================================
# 4. CUSTOM CSS
# ============================================================

render_html("""
<style>

/* ==========================================================
   GLOBAL DASHBOARD
========================================================== */

:root {
    --page: #101A2B;
    --surface: #172840;
    --surface-secondary: #1C304B;
    --surface-hover: #223955;

    --navy: #14243A;
    --blue: #315D9B;
    --accent: #5688D8;
    --teal: #36A6A0;
    --gold: #D5A64A;

    --text: #EAF0F8;
    --muted: #A7B5C8;
    --border: #2B405D;
    --grid: rgba(180,200,225,.13);

    --shadow: 0 5px 18px rgba(0,0,0,.16);
}

.stApp {
    background: var(--page) !important;
    color: var(--text) !important;
}

[data-testid="stAppViewContainer"] {
    background: var(--page) !important;
}

[data-testid="stMain"] {
    background: transparent !important;
}

html, body, [class*="css"] {
    font-family: "Segoe UI", Arial, sans-serif;
}

.block-container {
    max-width: 1800px;
    padding: 1.15rem clamp(1rem, 2vw, 2rem) 1.5rem;
}

header[data-testid="stHeader"],
div[data-testid="stToolbar"] {
    background: transparent !important;
}

#MainMenu,
footer {
    visibility: hidden;
}


/* ==========================================================
   HERO HEADER - COMPACT DASHBOARD STYLE
========================================================== */

.hero {
    background: linear-gradient(
        115deg,
        #14243A 0%,
        #203F63 68%,
        #315D9B 100%
    );

    border: 1px solid #355375;
    border-radius: 11px;
    padding: 17px 22px;
    margin-bottom: 13px;
    color: white;
    box-shadow: 0 6px 20px rgba(0,0,0,.18);
}

.hero-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 7px;
}

.hero-brand {
    font-size: .69rem;
    font-weight: 800;
    letter-spacing: 1.7px;
    color: #B8D2F2;
}

.hero-badge {
    font-size: .57rem;
    font-weight: 800;
    letter-spacing: .9px;
    padding: 5px 10px;
    border-radius: 20px;
    color: #B9F1E7;
    background: rgba(54,166,160,.18);
    border: 1px solid rgba(120,220,200,.25);
}

.hero-title {
    font-size: clamp(1.35rem, 2.2vw, 1.75rem);
    font-weight: 750;
    line-height: 1.3;
    color: #FFFFFF;
    margin: 0;
}

.hero-subtitle {
    font-size: .73rem;
    line-height: 1.5;
    color: #D0DCEB;
    margin-top: 3px;
}

.hero-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 12px 23px;
    margin-top: 11px;
    padding-top: 9px;
    border-top: 1px solid rgba(255,255,255,.16);
    font-size: .64rem;
    color: #C5D4E6;
}


/* ==========================================================
   SECTION HEADINGS
========================================================== */

.section-heading {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: .94rem;
    font-weight: 750;
    color: #EAF0F8;
    margin: 16px 0 9px;
    line-height: 1.5;
}

.section-marker {
    display: inline-block;
    width: 4px;
    min-width: 4px;
    height: 22px;
    background: linear-gradient(
        180deg,
        #5688D8,
        #36A6A0
    );
    border-radius: 5px;
}


/* ==========================================================
   FILTER PANEL
========================================================== */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    box-shadow: var(--shadow);
}


/* ==========================================================
   CHART PANEL BORDER REFINEMENT
========================================================== */

div[data-testid="stVerticalBlockBorderWrapper"]:has(.chart-header) {
    background: #172840 !important;
    border: 1px solid rgba(130,157,190,.20) !important;
    box-shadow: 0 3px 12px rgba(0,0,0,.10) !important;
}

.filter-label {
    color: #83A9DD;
    font-size: .61rem;
    font-weight: 800;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

.filter-info {
    color: #D0E1F5;
    background: #203650;
    border-left: 3px solid var(--accent);
    border-radius: 6px;
    font-size: .70rem;
    line-height: 1.65;
    padding: 8px 11px;
}

.filter-info b {
    color: #8EB4E5;
    font-size: .58rem;
    letter-spacing: .8px;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stMultiSelect"] label,
div[data-testid="stSlider"] label {
    color: #D5E1EF !important;
    font-size: .75rem;
    font-weight: 650;
}

div[data-baseweb="select"] > div {
    background: #20334D !important;
    border: 1px solid #3A5270 !important;
    border-radius: 6px !important;
    color: #EAF0F8 !important;
    box-shadow: none !important;
}

div[data-baseweb="select"] span {
    color: #EAF0F8 !important;
}

div[data-baseweb="select"] input {
    color: #FFFFFF !important;
}

div[data-baseweb="select"] > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(86,136,216,.14) !important;
}

div[data-baseweb="popover"] {
    background: #1C304B !important;
}

div[role="listbox"] {
    background: #1C304B !important;
}

div[role="option"] {
    color: #EAF0F8 !important;
}

div[role="option"]:hover {
    background: #315D9B !important;
}

div[data-testid="stSlider"] [role="slider"] {
    background: var(--accent) !important;
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(86,136,216,.13);
}

div[data-testid="stSlider"] [data-baseweb="slider"] {
    color: var(--accent);
}



/* ==========================================================
   KPI CARDS - COMPACT AND BALANCED
========================================================== */

.kpi-card {
    position: relative;

    background: linear-gradient(
        145deg,
        #1D314D 0%,
        #172840 100%
    );

    border: 1px solid #304663;
    border-radius: 9px;

    padding: 13px 15px 12px;

    min-height: 122px;
    height: auto;

    box-sizing: border-box;
    overflow: hidden;

    box-shadow: 0 3px 12px rgba(0,0,0,.12);

    transition: border-color .2s ease;
}

.kpi-card:hover {
    transform: none;
    border-color: #49658A;
    box-shadow: none;
}

.kpi-card::after {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    background: var(--accent);
}

.kpi-card.teal::after {
    background: var(--teal);
}

.kpi-card.navy::after {
    background: #7298C9;
}

.kpi-card.gold::after {
    background: var(--gold);
}


/* TOP LABEL AND ICON */

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 5px;
}

.kpi-label {
    color: #AAB9CE;
    font-size: .63rem;
    font-weight: 800;
    letter-spacing: .9px;
    text-transform: uppercase;
}


/* KPI ICON */

.kpi-icon {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 29px;
    height: 29px;
    flex-shrink: 0;
    border-radius: 7px;
    background: rgba(86,136,216,.15);
    color: #A7C8F2;
    font-size: .92rem;
}

.kpi-card.teal .kpi-icon {
    background: rgba(54,166,160,.15);
    color: #72D4C9;
}

.kpi-card.gold .kpi-icon {
    background: rgba(213,166,74,.14);
    color: #E9C477;
}


/* KPI VALUE */

.kpi-value {
    color: #FFFFFF;
    font-size: clamp(1.3rem, 1.8vw, 1.58rem);
    font-weight: 750;
    line-height: 1.25;
    letter-spacing: -.4px;
    overflow-wrap: anywhere;
    margin-top: 5px;
}


/* KPI DESCRIPTION */

.kpi-description {
    color: #99AFC7;
    font-size: .65rem;
    margin-top: 6px;
    padding-top: 0;
}


/* CAPTION */

div[data-testid="stCaptionContainer"] {
    color: #A2B2C7 !important;
    font-size: .66rem;
}

/* ==========================================================
   CHART CARDS
========================================================== */

.chart-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 5px;
    padding-bottom: 8px;
    border-bottom: 1px solid #3A506D;
}

.chart-title {
    font-size: .85rem;
    font-weight: 750;
    color: #E6EEF8;
    line-height: 1.45;
}

.chart-tag {
    font-size: .54rem;
    font-weight: 750;
    color: #9EC1EC;
    background: rgba(86,136,216,.12);
    border: 1px solid rgba(86,136,216,.24);
    padding: 4px 7px;
    border-radius: 5px;
    white-space: nowrap;
}

.chart-caption {
    color: #9DAFC5;
    font-size: .65rem;
    line-height: 1.5;
    margin-top: 4px;
    padding: 0 2px 3px;
}


/* ==========================================================
   KEY INSIGHTS CARDS
========================================================== */

.insight-card {
    background: linear-gradient(
        145deg,
        #1D314D,
        #172840
    );

    border: 1px solid #304663;
    border-radius: 9px;
    padding: 12px 13px;
    min-height: 82px;
    height: 100%;
    border-top: 2px solid var(--accent);
    box-shadow: 0 3px 10px rgba(0,0,0,.10);

    transition: transform .2s ease;
}

.insight-card.teal {
    border-top-color: var(--teal);
}

.insight-card.navy {
    border-top-color: #7298C9;
}

.insight-card.gold {
    border-top-color: var(--gold);
}

.insight-card:hover {
    transform: translateY(-2px);
}

.insight-label {
    color: #9FB2C9;
    font-size: .59rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .75px;
    margin-bottom: 7px;
}

.insight-value {
    color: #FFFFFF;
    font-size: .87rem;
    font-weight: 750;
    line-height: 1.4;
    overflow-wrap: anywhere;
}

.insight-detail {
    color: #9AADC4;
    font-size: .65rem;
    margin-top: 4px;
}


/* ==========================================================
   DATA EXPLORER
========================================================== */

div[data-testid="stExpander"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 9px !important;
    overflow: hidden;
}

div[data-testid="stExpander"] summary {
    color: #EAF0F8 !important;
    font-size: .78rem;
    font-weight: 700;
}

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 7px;
    overflow: hidden;
}

/* ==========================================================
   FOOTER - CENTERED PROJECT CREDITS
========================================================== */

.dashboard-footer {
    background: transparent;
    border: none;
    border-radius: 0;
    box-shadow: none;

    margin-top: 16px;
    padding: 12px 8px 5px;

    text-align: center;
    color: #A7B5C8;
    font-size: .65rem;
    line-height: 1.5;
}

/* Team members */

.footer-team {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;

    text-align: center;
    padding-bottom: 10px;
    border-bottom: 1px solid rgba(130,157,190,.20);
}

.footer-member {
    display: flex;
    justify-content: center;
    align-items: baseline;
    flex-wrap: wrap;
    column-gap: 10px;
    row-gap: 2px;
}

.footer-name {
    color: #DCE8F6;
    font-size: .64rem;
    font-weight: 650;
}

.footer-nim {
    color: #91A5BF;
    font-size: .62rem;
    font-variant-numeric: tabular-nums;
}

/* Dashboard information */

.footer-dashboard {
    text-align: center;
    padding-top: 9px;
    line-height: 1.8;
    color: #849BB5;
    font-size: .63rem;
}

.footer-dashboard strong {
    color: #B8CCE4;
    font-weight: 700;
    letter-spacing: .3px;
}

/* ==========================================================
   RESPONSIVE TABLET
========================================================== */

@media (max-width: 1050px) and (min-width: 761px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        align-items: stretch;
    }

    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        min-width: min(100%, 280px) !important;
        flex: 1 1 280px !important;
    }

    .kpi-value {
        font-size: 1.3rem;
    }
}


/* ==========================================================
   RESPONSIVE MOBILE
========================================================== */

@media (max-width: 760px) {

    .block-container {
        padding: .7rem .7rem 1rem;
    }

    div[data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        align-items: stretch !important;
        gap: 10px !important;
    }

    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    .hero {
        padding: 14px 14px;
    }

    .hero-title {
        font-size: 1.25rem;
    }

    .hero-subtitle {
        font-size: .65rem;
    }

    .hero-meta {
        gap: 8px 14px;
    }

    .hero-brand {
        font-size: .58rem;
    }

    .hero-badge {
        font-size: .48rem;
        padding: 4px 7px;
    }

    .kpi-card {
        min-height: 115px;
    }

    .chart-title {
        font-size: .81rem;
    }

    .chart-tag {
        font-size: .47rem;
        padding: 4px 5px;
    }

    .insight-card {
        min-height: 78px;
    }
}

@media (prefers-reduced-motion: reduce) {
    .kpi-card,
    .insight-card {
        transition: none;
    }
}


/* ==========================================================
   DASHBOARD GROUP LAYOUT RESPONSIVENESS
========================================================== */

@media (max-width: 1050px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

@media (max-width: 760px) {
    .filter-info {
        margin-top: 4px;
    }
}


/* ==========================================================
   LINE-ONLY NEON ACCENTS
   No glow on text, badges or any of the five diagrams
========================================================== */

/* Main header: glow follows the outer frame only */

.hero {
    border-color: rgba(86,136,216,.78);

    box-shadow:
        0 0 0 1px rgba(86,136,216,.16),
        0 0 6px rgba(86,136,216,.22),
        0 6px 20px rgba(0,0,0,.18);
}


/* Hero metadata divider */

.hero-meta {
    border-top-color: rgba(137,174,220,.30);
}


/* Section markers: narrow luminous line */

.section-marker {
    box-shadow: 0 0 5px rgba(86,136,216,.42);
}


/* KPI cards: keep glow only on their vertical accent lines */

.kpi-card {
    box-shadow: 0 3px 12px rgba(0,0,0,.12);
}

.kpi-card::after {
    box-shadow: 0 0 5px rgba(86,136,216,.48);
    filter: none;
}

.kpi-card.teal::after {
    box-shadow: 0 0 5px rgba(54,166,160,.48);
}

.kpi-card.navy::after {
    box-shadow: 0 0 5px rgba(114,152,201,.42);
}

.kpi-card.gold::after {
    box-shadow: 0 0 5px rgba(213,166,74,.42);
}


/* No glow on KPI icon or text */

.kpi-icon,
.kpi-label,
.kpi-value,
.kpi-description {
    text-shadow: none !important;
    filter: none !important;
    box-shadow: none;
}


/* Chart panel outline: clean border, without panel-wide neon */

div[data-testid="stVerticalBlockBorderWrapper"]:has(.chart-header) {
    background: #172840 !important;
    border: 1px solid rgba(130,157,190,.24) !important;
    box-shadow: none !important;
}

/* Chart heading separator: glow is limited to the line itself */

.chart-header {
    position: relative;
    border-bottom: 0 !important;
    padding-bottom: 9px;
}

.chart-header::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 1px;
    background: rgba(115,153,199,.58);
    box-shadow: 0 0 4px rgba(86,136,216,.42);
    pointer-events: none;
}


/* Text, tags and descriptions have no glow */

.chart-title,
.chart-tag,
.chart-caption,
.filter-label,
.filter-info,
.insight-label,
.insight-value,
.insight-detail {
    text-shadow: none !important;
    filter: none !important;
}

.chart-tag {
    box-shadow: none !important;
}


/* Insight cards: glow only on their top accent line */

.insight-card {
    position: relative;
    box-shadow: none !important;
}

.insight-card::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    top: 0;
    height: 2px;
    background: var(--accent);
    box-shadow: 0 0 5px rgba(86,136,216,.42);
    pointer-events: none;
}

.insight-card.teal::after {
    background: var(--teal);
    box-shadow: 0 0 5px rgba(54,166,160,.42);
}

.insight-card.navy::after {
    background: #7298C9;
    box-shadow: 0 0 5px rgba(114,152,201,.38);
}

.insight-card.gold::after {
    background: var(--gold);
    box-shadow: 0 0 5px rgba(213,166,74,.38);
}


@media (prefers-reduced-motion: reduce) {
    .kpi-card,
    .insight-card {
        transition: none !important;
    }
}


/* ==========================================================
   PLOTLY SCROLL PERFORMANCE
   Reduce rendering work for off-screen charts
========================================================== */

div[data-testid="stPlotlyChart"] {
    content-visibility: auto;
    contain-intrinsic-size: 260px;
}


</style>
""")


# ============================================================
# 5. LOAD DATA
# ============================================================

@st.cache_data
def load_data(path):

    data = pd.read_csv(path)
    data.columns = data.columns.str.strip()

    numeric_columns = [
        "Year",
        "CountryID",
        GDP_COL,
        GNI_COL,
        POPULATION_COL,
        GNI_PER_CAPITA_COL
    ] + list(SECTOR_COLUMNS.values())

    for column in numeric_columns:

        if column in data.columns:

            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            )

    data["Country"] = (
        data["Country"]
        .astype(str)
        .str.strip()
    )

    return data


# ============================================================
# 6. DATA VALIDATION
# ============================================================

if not os.path.exists(DATA_PATH):

    st.error(
        f"Dataset tidak ditemukan: {DATA_PATH}"
    )

    st.info(
        "Pastikan file global_economy_cleaned.csv "
        "berada di dalam folder data."
    )

    st.stop()


df = load_data(DATA_PATH)


required_columns = [
    "Country",
    "Year",
    GDP_COL,
    GNI_COL,
    POPULATION_COL,
    GNI_PER_CAPITA_COL
]


missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]


if missing_columns:

    st.error(
        "Kolom berikut tidak ditemukan: "
        + ", ".join(missing_columns)
    )

    st.stop()


df = df.dropna(
    subset=["Country", "Year"]
)


if df.empty:

    st.error(
        "Dataset tidak memiliki data yang dapat ditampilkan."
    )

    st.stop()


years = sorted(
    df["Year"].dropna().astype(int).unique()
)

countries = sorted(
    df["Country"].dropna().unique()
)


if not years or not countries:

    st.error(
        "Data negara atau tahun tidak tersedia."
    )

    st.stop()


# ============================================================
# 7. HELPER FUNCTIONS
# ============================================================

def format_currency(value):

    if pd.isna(value):
        return "N/A"

    absolute_value = abs(value)

    if absolute_value >= 1e12:
        return f"${value / 1e12:,.2f} T"

    if absolute_value >= 1e9:
        return f"${value / 1e9:,.2f} B"

    if absolute_value >= 1e6:
        return f"${value / 1e6:,.2f} M"

    return f"${value:,.2f}"


def format_population(value):

    if pd.isna(value):
        return "N/A"

    if value >= 1e9:
        return f"{value / 1e9:,.2f} B"

    if value >= 1e6:
        return f"{value / 1e6:,.2f} M"

    return f"{value:,.0f}"


def section_title(title):

    render_html(f"""
        <div class="section-heading">
            <span class="section-marker"></span>
            {html.escape(str(title))}
        </div>
    """)


def chart_heading(title, tag):

    render_html(f"""
        <div class="chart-header">
            <div class="chart-title">
                {html.escape(str(title))}
            </div>
            <div class="chart-tag">
                {html.escape(str(tag))}
            </div>
        </div>
    """)


def insight_card(label, value, detail, style=""):

    render_html(f"""
        <div class="insight-card {style}">
            <div class="insight-label">
                {html.escape(str(label))}
            </div>
            <div class="insight-value">
                {html.escape(str(value))}
            </div>
            <div class="insight-detail">
                {html.escape(str(detail))}
            </div>
        </div>
    """)


# ============================================================
# 8. HERO HEADER
# ============================================================

render_html("""
    <div class="hero">
        <div class="hero-top">
            <div class="hero-brand">
                🌍 GLOBAL ECONOMY · DATA INTELLIGENCE
            </div>
            <div class="hero-badge">
                ECONOMIC ANALYTICS
            </div>
        </div>
        <div class="hero-title">
            Global Economic Intelligence
        </div>
        <div class="hero-subtitle">
            Explore global economic growth, compare country performance,
            and understand economic indicators across time.
        </div>
        <div class="hero-meta">
            <span>📊 Historical Economic Data: 1970 — 2021</span>
            <span>🌐 220 Countries</span>
        </div>
    </div>
""")

# ============================================================
# 9. DASHBOARD FILTERS - FULL WIDTH HORIZONTAL
# ============================================================

with st.container(border=True):

    render_html("""
        <div class="filter-label">
            DASHBOARD FILTERS
        </div>
    """)

    filter_year_col, filter_country_col, filter_info_col = st.columns(
        [1.0, 2.1, 0.95],
        gap="medium"
    )

    # YEAR RANGE
    with filter_year_col:

        selected_years = st.slider(
            "Rentang Tahun",
            min_value=int(min(years)),
            max_value=int(max(years)),
            value=(
                int(min(years)),
                int(max(years))
            ),
            step=1
        )

    # COUNTRY SELECTION
    with filter_country_col:

        selected_countries = st.multiselect(
            "Pilih Negara",
            options=countries,
            default=[],
            placeholder="Semua negara",
            help=(
                "Kosongkan pilihan untuk menampilkan "
                "seluruh negara."
            )
        )

    filtered_countries = (
        selected_countries
        if selected_countries
        else countries
    )

    # SELECTED DATA INFORMATION
    with filter_info_col:

        render_html(f"""
            <div class="filter-info">
                <b>DATA TERPILIH</b><br>
                {len(filtered_countries):,} negara<br>
                Periode {selected_years[0]}–{selected_years[1]}
            </div>
        """)

# ============================================================
# 10. FILTER DATA
# ============================================================

filtered_df = df[
    (df["Year"] >= selected_years[0]) &
    (df["Year"] <= selected_years[1]) &
    (df["Country"].isin(filtered_countries))
].copy()


if filtered_df.empty:

    st.warning(
        "Tidak ada data yang sesuai dengan filter."
    )

    st.stop()


latest_year = int(
    filtered_df["Year"].max()
)


latest_data = filtered_df[
    filtered_df["Year"] == latest_year
].copy()

# ============================================================
# ANALYSIS SCOPE
# Determine the actual country coverage in the latest year.
# ============================================================

available_country_count = latest_data["Country"].nunique()

is_global_scope = (
    set(filtered_countries) == set(countries)
)

is_single_country = (
    available_country_count == 1
)

# ============================================================
# 11. KPI CALCULATIONS
# ============================================================

total_gdp = latest_data[GDP_COL].sum(
    min_count=1
)

total_gni = latest_data[GNI_COL].sum(
    min_count=1
)

total_population = latest_data[POPULATION_COL].sum(
    min_count=1
)


valid_pc = latest_data.dropna(
    subset=[
        GNI_PER_CAPITA_COL,
        POPULATION_COL
    ]
)


valid_pc = valid_pc[
    valid_pc[POPULATION_COL] > 0
]


weighted_gni_pc = (
    np.average(
        valid_pc[GNI_PER_CAPITA_COL],
        weights=valid_pc[POPULATION_COL]
    )
    if not valid_pc.empty
    else np.nan
)


# ============================================================
# 12. ECONOMIC OVERVIEW KPI - DYNAMIC SCOPE
# ============================================================

# Determine KPI labels based on the selected country scope.
# Global: all countries.
# Single: one selected country.
# Multiple: combined values of selected countries.

if is_global_scope:

    gdp_kpi_label = "TOTAL GDP GLOBAL"
    gni_kpi_label = "TOTAL GNI GLOBAL"
    population_kpi_label = "TOTAL POPULATION GLOBAL"
    gni_pc_kpi_label = "WEIGHTED GNI PER CAPITA GLOBAL"

    overview_scope_description = (
        "Nilai agregat berdasarkan seluruh negara dalam dataset. "
        f"Pada tahun {latest_year}, "
        f"{available_country_count} negara memiliki data."
    )

elif len(filtered_countries) == 1:

    selected_country_name = filtered_countries[0]

    gdp_kpi_label = "TOTAL GDP NEGARA TERPILIH"
    gni_kpi_label = "TOTAL GNI NEGARA TERPILIH"
    population_kpi_label = "TOTAL POPULATION NEGARA TERPILIH"
    gni_pc_kpi_label = "WEIGHTED GNI PER CAPITA NEGARA TERPILIH"

    overview_scope_description = (
        f"Nilai berdasarkan data negara {selected_country_name} "
        f"pada tahun {latest_year}."
    )

else:

    gdp_kpi_label = "TOTAL GDP GABUNGAN NEGARA TERPILIH"
    gni_kpi_label = "TOTAL GNI GABUNGAN NEGARA TERPILIH"
    population_kpi_label = "TOTAL POPULATION GABUNGAN NEGARA TERPILIH"
    gni_pc_kpi_label = "WEIGHTED GNI PER CAPITA NEGARA TERPILIH"

    overview_scope_description = (
        f"Nilai agregat berdasarkan {len(filtered_countries)} negara "
        f"yang dipilih. Pada tahun {latest_year}, "
        f"{available_country_count} negara memiliki data."
    )


# SECTION TITLE

section_title(
    f"ECONOMIC OVERVIEW · {latest_year}"
)


# KPI LAYOUT

k1, k2, k3, k4 = st.columns(
    4,
    gap="medium"
)


# ------------------------------------------------------------
# TOTAL GDP
# ------------------------------------------------------------

with k1:

    render_html(f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <div class="kpi-label">
                    {html.escape(gdp_kpi_label)}
                </div>
                <div class="kpi-icon">📈</div>
            </div>

            <div class="kpi-value">
                {format_currency(total_gdp)}
            </div>

            <div class="kpi-description">
                Gross Domestic Product
            </div>
        </div>
    """)


# ------------------------------------------------------------
# TOTAL GNI
# ------------------------------------------------------------

with k2:

    render_html(f"""
        <div class="kpi-card teal">
            <div class="kpi-top">
                <div class="kpi-label">
                    {html.escape(gni_kpi_label)}
                </div>
                <div class="kpi-icon">🏛️</div>
            </div>

            <div class="kpi-value">
                {format_currency(total_gni)}
            </div>

            <div class="kpi-description">
                Gross National Income
            </div>
        </div>
    """)


# ------------------------------------------------------------
# TOTAL POPULATION
# ------------------------------------------------------------

with k3:

    render_html(f"""
        <div class="kpi-card navy">
            <div class="kpi-top">
                <div class="kpi-label">
                    {html.escape(population_kpi_label)}
                </div>
                <div class="kpi-icon">👥</div>
            </div>

            <div class="kpi-value">
                {format_population(total_population)}
            </div>

            <div class="kpi-description">
                Combined population
            </div>
        </div>
    """)


# ------------------------------------------------------------
# WEIGHTED GNI PER CAPITA
# ------------------------------------------------------------

with k4:

    gni_per_capita_display = (
        "$" + format(weighted_gni_pc, ",.2f")
        if pd.notna(weighted_gni_pc)
        else "N/A"
    )

    render_html(f"""
        <div class="kpi-card gold">
            <div class="kpi-top">
                <div class="kpi-label">
                    {html.escape(gni_pc_kpi_label)}
                </div>
                <div class="kpi-icon">💰</div>
            </div>

            <div class="kpi-value">
                {gni_per_capita_display}
            </div>

            <div class="kpi-description">
                Population-weighted average
            </div>
        </div>
    """)


# KPI EXPLANATION

st.caption(
    overview_scope_description
    + " Seluruh KPI menggunakan tahun terakhir yang tersedia "
      f"pada hasil filter ({latest_year}) dan dihitung berdasarkan "
      "data yang tersedia."
)

# ============================================================
# 13. PREPARE VISUALIZATIONS
# ============================================================

CHART_FONT = {
    "family": "Segoe UI, Arial, sans-serif",
    "color": "#B9C9DC",
    "size": 10
}


PLOTLY_CONFIG = {
    "displayModeBar": False,
    "scrollZoom": False,
    "responsive": True
}

def apply_chart_layout(fig, height=230, margin=None):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        margin=margin or dict(
            l=8,
            r=12,
            t=10,
            b=8
        ),
        font=CHART_FONT,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel=dict(
            bgcolor="#20344E",
            bordercolor="#5688D8",
            font=dict(
                color="#FFFFFF",
                family="Segoe UI"
            )
        )
    )

    return fig


# ------------------------------------------------------------
# 13.1 GDP DEVELOPMENT OVER TIME
# Main identity: Accent Blue
# ------------------------------------------------------------

trend = (
    filtered_df
    .groupby("Year", as_index=False)[GDP_COL]
    .sum(min_count=1)
    .sort_values("Year")
)


fig_trend = px.line(
    trend,
    x="Year",
    y=GDP_COL,
    markers=True,
    template="plotly_dark",
    labels={
        "Year": "Year",
        GDP_COL: "GDP (USD)"
    }
)


fig_trend.update_traces(
    line=dict(
        width=3,
        color=ACCENT
    ),
    marker=dict(
        size=5,
        color=TEAL,
        line=dict(
            width=1,
            color="#DDEAF8"
        )
    ),
    hovertemplate=(
        "Year: %{x}<br>"
        "GDP: $%{y:,.0f}"
        "<extra></extra>"
    )
)


fig_trend.update_layout(
    hovermode="x unified",
    showlegend=False,
    xaxis=dict(
        title=None,
        showgrid=False,
        tickfont=dict(
            size=9,
            color=MUTED_COLOR
        )
    ),
    yaxis=dict(
        tickformat="~s",
        title=None,
        gridcolor=CHART_GRID,
        zeroline=False,
        tickfont=dict(
            size=9,
            color=MUTED_COLOR
        )
    )
)


apply_chart_layout(
    fig_trend,
    height=230
)



# ------------------------------------------------------------
# 13.2 GDP RANKING
# Adaptive ranking based on selected country scope
# ------------------------------------------------------------

# Determine the number of countries to display.
# Global scope: Top 10 countries.
# Selected scope: Display all selected countries.

ranking_limit = (
    10 if is_global_scope else available_country_count
)

gdp_country = (
    latest_data
    .groupby("Country", as_index=False)[GDP_COL]
    .sum(min_count=1)
    .dropna(subset=[GDP_COL])
    .sort_values(GDP_COL, ascending=False)
    .head(ranking_limit)
    .sort_values(GDP_COL, ascending=True)
)

# Dynamic chart title and tag
if is_global_scope:
    ranking_title = f"Top 10 Countries by GDP — {latest_year}"
    ranking_tag = "GLOBAL RANKING"

elif is_single_country:
    ranking_title = f"GDP of Selected Country — {latest_year}"
    ranking_tag = "COUNTRY OVERVIEW"

else:
    ranking_title = f"GDP by Selected Countries — {latest_year}"
    ranking_tag = "COUNTRY COMPARISON"


if not gdp_country.empty:

    fig_country = px.bar(
        gdp_country,
        x=GDP_COL,
        y="Country",
        orientation="h",
        text=GDP_COL,
        template="plotly_dark",
        labels={
            GDP_COL: "GDP (USD)",
            "Country": ""
        }
    )

    ranking_colors = [
        "#8FB4E2",
        "#7EA8DC",
        "#6D9BD4",
        "#5D8ECB",
        "#4D80BE",
        "#4273AF",
        "#37669F",
        "#315D9B",
        "#294F87",
        "#234472"
    ]

    fig_country.update_traces(
        marker=dict(
            color=ranking_colors[:len(gdp_country)],
            line=dict(width=0)
        ),
        texttemplate="%{x:.3s}",
        textposition="outside",
        textfont=dict(
            size=8,
            color="#DCE8F6"
        ),
        cliponaxis=False,
        hovertemplate=(
            "Country: %{y}<br>"
            "GDP: $%{x:,.0f}"
            "<extra></extra>"
        )
    )

    fig_country.update_layout(
        xaxis=dict(
            tickformat="~s",
            title=None,
            gridcolor=CHART_GRID,
            tickfont=dict(
                size=8,
                color=MUTED_COLOR
            )
        ),
        yaxis=dict(
            title=None,
            showgrid=False,
            tickfont=dict(
                size=8,
                color="#D5E1F0"
            )
        ),
        showlegend=False
    )

    apply_chart_layout(
        fig_country,
        height=230,
        margin=dict(
            l=5,
            r=48,
            t=10,
            b=8
        )
    )


# ------------------------------------------------------------
# 13.3 ECONOMIC SECTOR COMPOSITION
# Main identity: Blue to Teal
# ------------------------------------------------------------

sector_data = []

for name, column in SECTOR_COLUMNS.items():

    if column in latest_data.columns:

        value = latest_data[column].sum(
            min_count=1
        )

        if pd.notna(value) and value > 0:

            sector_data.append({
                "Sector": name,
                "Value": value
            })


sector_df = pd.DataFrame(sector_data)


if not sector_df.empty:

    fig_sector = px.treemap(
        sector_df,
        path=["Sector"],
        values="Value",
        color="Value",
        color_continuous_scale=[
            "#234472",
            "#315D9B",
            "#5688D8",
            "#36A6A0",
            "#70BFB7"
        ],
        template="plotly_dark"
    )


    fig_sector.update_traces(
        textinfo="label+percent entry",
        textfont=dict(
            size=10,
            color="#FFFFFF"
        ),
        marker=dict(
            line=dict(
                color="#172840",
                width=3
            )
        ),
        hovertemplate=(
            "Sector: %{label}<br>"
            "Value: $%{value:,.0f}<br>"
            "Share: %{percentEntry:.2%}"
            "<extra></extra>"
        )
    )


    apply_chart_layout(
        fig_sector,
        height=230,
        margin=dict(
            l=2,
            r=2,
            t=5,
            b=2
        )
    )


    fig_sector.update_layout(
        coloraxis_showscale=False
    )



# ------------------------------------------------------------
# 13.4 GDP VS GNI PER CAPITA
# Main identity: Teal
# ------------------------------------------------------------

scatter = latest_data.dropna(
    subset=[
        GDP_COL,
        GNI_PER_CAPITA_COL
    ]
).copy()

scatter = scatter[
    (scatter[GDP_COL] > 0) &
    (scatter[GNI_PER_CAPITA_COL] > 0)
]

# Count countries with valid data for this chart.
scatter_country_count = scatter["Country"].nunique()

if scatter_country_count >= 2:

    fig_scatter = px.scatter(
        scatter,
        x=GDP_COL,
        y=GNI_PER_CAPITA_COL,
        hover_name="Country",
        render_mode="webgl",
        template="plotly_dark",
        labels={
            GDP_COL: "GDP (USD)",
            GNI_PER_CAPITA_COL: "GNI per Capita (USD)"
        }
    )

    fig_scatter.update_traces(
        marker=dict(
            size=7,
            color=TEAL,
            opacity=0.80,
            line=dict(
                width=0.6,
                color="#B8CDE5"
            )
        ),
        hovertemplate=(
            "Country: %{hovertext}<br>"
            "GDP: $%{x:,.0f}<br>"
            "GNI per Capita: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig_scatter.update_layout(
        xaxis=dict(
            type="log",
            title="GDP (USD)",
            gridcolor=CHART_GRID,
            tickfont=dict(
                size=8,
                color=MUTED_COLOR
            )
        ),
        yaxis=dict(
            title="GNI per Capita",
            gridcolor=CHART_GRID,
            tickfont=dict(
                size=8,
                color=MUTED_COLOR
            )
        ),
        showlegend=False
    )

    apply_chart_layout(
        fig_scatter,
        height=230
    )



# ------------------------------------------------------------
# 13.5 POPULATION VS GDP BUBBLE CHART
# Main identity: Light Blue
# ------------------------------------------------------------

bubble = latest_data.dropna(
    subset=[
        POPULATION_COL,
        GDP_COL,
        GNI_PER_CAPITA_COL
    ]
).copy()

bubble = bubble[
    (bubble[POPULATION_COL] > 0) &
    (bubble[GDP_COL] > 0) &
    (bubble[GNI_PER_CAPITA_COL] > 0)
]

# Count countries with valid data for this chart.
bubble_country_count = bubble["Country"].nunique()

if bubble_country_count >= 2:

    fig_bubble = px.scatter(
        bubble,
        x=POPULATION_COL,
        y=GDP_COL,
        size=GNI_PER_CAPITA_COL,
        size_max=30,
        hover_name="Country",
        custom_data=[GNI_PER_CAPITA_COL],
        color_discrete_sequence=["#83AEE2"],
        render_mode="webgl",
        template="plotly_dark",
        labels={
            POPULATION_COL: "Population",
            GDP_COL: "GDP (USD)"
        }
    )

    fig_bubble.update_traces(
        marker=dict(
            opacity=0.76,
            line=dict(
                width=0.7,
                color="#C6E6E3"
            )
        ),
        hovertemplate=(
            "Country: %{hovertext}<br>"
            "Population: %{x:,.0f}<br>"
            "GDP: $%{y:,.0f}<br>"
            "GNI per Capita: $%{customdata[0]:,.2f}"
            "<extra></extra>"
        )
    )

    fig_bubble.update_layout(
        xaxis=dict(
            type="log",
            title="Population",
            gridcolor=CHART_GRID,
            tickfont=dict(
                size=8,
                color=MUTED_COLOR
            )
        ),
        yaxis=dict(
            type="log",
            title="GDP (USD)",
            gridcolor=CHART_GRID,
            tickfont=dict(
                size=8,
                color=MUTED_COLOR
            )
        ),
        showlegend=False
    )

    apply_chart_layout(
        fig_bubble,
        height=230
    )

# ============================================================
# 14. KEY ECONOMIC INSIGHTS
# ============================================================

insights = []

# ------------------------------------------------------------
# 14.1 HIGHEST GDP
# ------------------------------------------------------------

gdp_insight = (
    latest_data
    .groupby("Country", as_index=False)[GDP_COL]
    .sum(min_count=1)
    .dropna(subset=[GDP_COL])
    .sort_values(GDP_COL, ascending=False)
)

if not gdp_insight.empty:

    top_gdp = gdp_insight.iloc[0]

    if is_single_country:
        gdp_label = "GDP NEGARA TERPILIH"

    elif is_global_scope:
        gdp_label = "GDP TERTINGGI SECARA GLOBAL"

    else:
        gdp_label = "GDP TERTINGGI DI ANTARA NEGARA TERPILIH"

    insights.append((
        gdp_label,
        top_gdp["Country"],
        format_currency(top_gdp[GDP_COL])
    ))


# ------------------------------------------------------------
# 14.2 GDP CHANGE
# ------------------------------------------------------------

valid_trend = trend.dropna(
    subset=[GDP_COL]
)

if len(valid_trend) >= 2:

    first = valid_trend.iloc[0][GDP_COL]
    last = valid_trend.iloc[-1][GDP_COL]

    if first != 0:

        change = (
            (last - first) / abs(first) * 100
        )

        if is_single_country:
            change_label = "PERUBAHAN GDP NEGARA TERPILIH"

        elif is_global_scope:
            change_label = "PERUBAHAN GDP AGREGAT SECARA GLOBAL"

        else:
            change_label = "PERUBAHAN GDP AGREGAT NEGARA TERPILIH"

        insights.append((
            change_label,
            f"{change:,.2f}%",
            f"{int(valid_trend.iloc[0]['Year'])}–"
            f"{int(valid_trend.iloc[-1]['Year'])}"
        ))


# ------------------------------------------------------------
# 14.3 LARGEST ECONOMIC SECTOR
# ------------------------------------------------------------

if not sector_df.empty:

    top_sector = sector_df.sort_values(
        "Value",
        ascending=False
    ).iloc[0]

    if is_single_country:
        sector_label = "SEKTOR TERBESAR NEGARA TERPILIH"

    elif is_global_scope:
        sector_label = "SEKTOR TERBESAR SECARA GLOBAL"

    else:
        sector_label = "SEKTOR TERBESAR DALAM CAKUPAN TERPILIH"

    insights.append((
        sector_label,
        top_sector["Sector"],
        format_currency(top_sector["Value"])
    ))


# ------------------------------------------------------------
# 14.4 LARGEST POPULATION
# ------------------------------------------------------------

pop_rank = latest_data.dropna(
    subset=[POPULATION_COL]
).sort_values(
    POPULATION_COL,
    ascending=False
)

if not pop_rank.empty:

    top_pop = pop_rank.iloc[0]

    if is_single_country:
        population_label = "POPULASI NEGARA TERPILIH"

    elif is_global_scope:
        population_label = "POPULASI TERBESAR SECARA GLOBAL"

    else:
        population_label = "POPULASI TERBESAR DI ANTARA NEGARA TERPILIH"

    insights.append((
        population_label,
        top_pop["Country"],
        format_population(top_pop[POPULATION_COL])
    ))


# ------------------------------------------------------------
# 14.5 DISPLAY INSIGHTS
# ------------------------------------------------------------

section_title(
    "KEY ECONOMIC INSIGHTS"
)

# Explain the scope of the displayed insights.

if is_single_country:

    insight_scope = (
        "Insight ditampilkan untuk negara terpilih "
        f"({latest_data['Country'].dropna().iloc[0]})."
    )

elif is_global_scope:

    insight_scope = (
        "Insight mencerminkan perbandingan global "
        "berdasarkan data negara yang tersedia."
    )

else:

    insight_scope = (
        f"Insight dihitung berdasarkan {available_country_count} negara "
        "yang memiliki data pada tahun terakhir hasil filter."
    )

st.caption(
    insight_scope
    + " Perubahan GDP dihitung berdasarkan nilai awal dan akhir "
      "dalam rentang tahun yang dipilih."
)


insight_styles = [
    "",
    "teal",
    "navy",
    "gold"
]


if insights:

    insight_columns = st.columns(
        len(insights),
        gap="medium"
    )

    for i, (column, item) in enumerate(
        zip(insight_columns, insights)
    ):

        label, value, detail = item

        with column:

            insight_card(
                label,
                value,
                detail,
                insight_styles[i % len(insight_styles)]
            )

else:

    st.info(
        "Belum tersedia cukup data untuk menghasilkan insight."
    )

# ============================================================
# 14. GLOBAL ECONOMIC GROWTH & COUNTRY RANKING
# ============================================================

section_title(
    "GLOBAL ECONOMIC GROWTH & COUNTRY RANKING"
)

# Two charts in one row.
# GDP trend receives slightly more space than country ranking.

trend_col, rank_col = st.columns(
    [1.25, 1],
    gap="medium"
)



# GDP TREND
with trend_col:

    with st.container(border=True):

        chart_heading(
            "GDP Development Over Time",
            "TREND ANALYSIS"
        )

        st.plotly_chart(
            fig_trend,
            width="stretch",
            config=PLOTLY_CONFIG
        )

        if is_single_country:
            trend_caption = (
                "Perkembangan GDP negara terpilih dari waktu ke waktu."
            )

        elif is_global_scope:
            trend_caption = (
                "Perkembangan total GDP global berdasarkan negara "
                "yang memiliki data pada setiap tahun."
            )

        else:
            trend_caption = (
                "Perkembangan total GDP negara-negara terpilih "
                "dari waktu ke waktu."
            )

        render_html(f"""
            <div class="chart-caption">
                {html.escape(trend_caption)}
                Perubahan cakupan negara dan ketersediaan data
                antarperiode tetap perlu diperhatikan.
            </div>
        """)



# COUNTRY RANKING
with rank_col:

    with st.container(border=True):

        chart_heading(
            ranking_title,
            ranking_tag
        )

        if not gdp_country.empty:

            st.plotly_chart(
                fig_country,
                width="stretch",
                config=PLOTLY_CONFIG
            )

        else:

            st.info(
                "Data GDP per negara tidak tersedia."
            )

        if is_global_scope:
            ranking_caption = (
                "Sepuluh negara dengan GDP tertinggi pada tahun "
                "terakhir hasil filter."
            )

        elif is_single_country:
            ranking_caption = (
                "Nilai GDP negara yang dipilih pada tahun "
                "terakhir hasil filter."
            )

        else:
            ranking_caption = (
                "Perbandingan GDP seluruh negara yang dipilih "
                "pada tahun terakhir hasil filter."
            )

        render_html(f"""
            <div class="chart-caption">
                {html.escape(ranking_caption)}
            </div>
        """)


# ============================================================
# 15. ECONOMIC STRUCTURE & COUNTRY INDICATORS
# ============================================================

section_title(
    "ECONOMIC STRUCTURE & COUNTRY INDICATORS"
)

# Three charts in one row, with equal visual weight.

sector_col, scatter_col, bubble_col = st.columns(
    3,
    gap="medium"
)


# SECTOR COMPOSITION
with sector_col:

    with st.container(border=True):

        chart_heading(
            f"Sector Composition — {latest_year}",
            "SECTOR ANALYSIS"
        )

        if not sector_df.empty:

            st.plotly_chart(
                fig_sector,
                width="stretch",
                config=PLOTLY_CONFIG
            )

        else:

            st.info(
                "Data sektor ekonomi tidak tersedia."
            )

        render_html("""
            <div class="chart-caption">
                Komposisi sektor berdasarkan indikator ekonomi
                yang tersedia.
            </div>
        """)



# GDP VS GNI PER CAPITA
with scatter_col:

    with st.container(border=True):

        chart_heading(
            f"GDP vs GNI per Capita — {latest_year}",
            "COUNTRY COMPARISON"
        )

        if scatter_country_count >= 2:

            st.plotly_chart(
                fig_scatter,
                width="stretch",
                config=PLOTLY_CONFIG
            )

            scatter_caption = (
                "Setiap titik mewakili satu negara. "
                "Sumbu GDP menggunakan skala logaritmik."
            )

        elif scatter_country_count == 1:

            st.info(
                "Perbandingan antarnegara tidak tersedia karena "
                "hanya satu negara yang memiliki data valid. "
                "Pilih minimal dua negara untuk melihat pola "
                "hubungan antarindikator."
            )

            scatter_caption = (
                "Grafik membutuhkan minimal dua negara dengan "
                "data GDP dan GNI per kapita yang valid."
            )

        else:

            st.info(
                "Tidak tersedia cukup data positif untuk "
                "membentuk scatter plot."
            )

            scatter_caption = (
                "Data GDP dan GNI per kapita yang valid "
                "tidak tersedia untuk perbandingan."
            )

        render_html(f"""
            <div class="chart-caption">
                {html.escape(scatter_caption)}
            </div>
        """)


# POPULATION VS GDP
with bubble_col:

    with st.container(border=True):

        chart_heading(
            f"Population vs GDP — {latest_year}",
            "POPULATION ANALYSIS"
        )

        if bubble_country_count >= 2:

            st.plotly_chart(
                fig_bubble,
                width="stretch",
                config=PLOTLY_CONFIG
            )

            bubble_caption = (
                "Posisi menunjukkan populasi dan GDP, sedangkan "
                "ukuran gelembung menunjukkan GNI per kapita."
            )

        elif bubble_country_count == 1:

            st.info(
                "Perbandingan antarnegara tidak tersedia karena "
                "hanya satu negara yang memiliki data valid. "
                "Pilih minimal dua negara untuk melihat pola "
                "hubungan populasi dan GDP."
            )

            bubble_caption = (
                "Grafik membutuhkan minimal dua negara dengan "
                "data populasi, GDP, dan GNI per kapita yang valid."
            )

        else:

            st.info(
                "Tidak tersedia cukup data untuk membentuk "
                "bubble chart."
            )

            bubble_caption = (
                "Data populasi, GDP, dan GNI per kapita yang valid "
                "tidak tersedia untuk perbandingan."
            )

        render_html(f"""
            <div class="chart-caption">
                {html.escape(bubble_caption)}
            </div>
        """)

# ============================================================
# 17. DATA TABLE
# ============================================================

with st.expander(
    "📋 Lihat Data yang Digunakan"
):

    display_columns = [
        "Country",
        "Year",
        GDP_COL,
        GNI_COL,
        POPULATION_COL,
        GNI_PER_CAPITA_COL
    ]

    st.dataframe(
        latest_data[display_columns].sort_values(
            GDP_COL,
            ascending=False,
            na_position="last"
        ),
        width="stretch",
        hide_index=True
    )

# ============================================================
# 18. FOOTER - CENTERED PROJECT CREDITS
# ============================================================

render_html("""
    <div class="dashboard-footer">

        <!-- PROJECT TEAM -->
        <div class="footer-team">

            <div class="footer-member">
                <span class="footer-name">
                    FEBRIAN NUR HIDAYAT
                </span>
                <span class="footer-nim">
                    2330105030026
                </span>
            </div>

            <div class="footer-member">
                <span class="footer-name">
                    RIZQULLAH FALAH MAHENDRA
                </span>
                <span class="footer-nim">
                    2330105030016
                </span>
            </div>

        </div>

        <!-- DASHBOARD INFORMATION -->
        <div class="footer-dashboard">

            <strong>
                GLOBAL ECONOMY · ECONOMIC INTELLIGENCE DASHBOARD
            </strong>

            <br>

            Data Source: Global Economy Indicators (Kaggle)

            <br>

            Developed using Python · Streamlit · Pandas · Plotly

        </div>

    </div>
""")
