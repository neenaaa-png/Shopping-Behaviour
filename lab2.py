import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Shopping Behaviour",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── GLOBAL STYLES ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Root palette ── */
:root {
    --bg:        #0d0f14;
    --surface:   #13161e;
    --surface2:  #1a1e2a;
    --border:    #252a38;
    --accent:    #f0c040;
    --accent2:   #e05a5a;
    --text:      #e8eaf0;
    --muted:     #6b7280;
    --radius:    12px;
}

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg);
    color: var(--text);
}

.main { background-color: var(--bg); }
.block-container { padding: 3.5rem 2.5rem 4rem; max-width: 1400px; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background-color: var(--surface);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--text) !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: var(--surface2);
    border-color: var(--border);
    border-radius: 8px;
    color: var(--text);
}
[data-testid="stSidebar"] .sidebar-brand {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--accent);
    margin-bottom: 0.25rem;
}
[data-testid="stSidebar"] .sidebar-sub {
    font-size: 0.78rem;
    color: var(--muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}
[data-testid="stSidebar"] .filter-label {
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin: 1.2rem 0 0.3rem;
}

/* ── Headings ── */
h1, h2, h3 { font-family: 'Syne', sans-serif; }

/* ── Page title ── */
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(1.8rem, 3.5vw, 2.8rem);
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.1;
    color: var(--text);
    margin-top: 0.5rem;
    margin-bottom: 0.2rem;
}
.page-title span { color: var(--accent); }
.page-subtitle {
    font-size: 0.9rem;
    color: var(--muted);
    letter-spacing: 0.04em;
    margin-bottom: 2rem;
}

/* ── KPI cards ── */
.kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem 1.6rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s;
}
.kpi-card:hover { border-color: var(--accent); }
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--accent);
    opacity: 0.7;
}
.kpi-label {
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 0.6rem;
}
.kpi-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text);
    line-height: 1;
}
.kpi-icon {
    position: absolute;
    top: 1.1rem; right: 1.2rem;
    width: 28px; height: 28px;
    opacity: 0.35;
}
.kpi-icon svg { width: 100%; height: 100%; }

/* ── Section headers ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin: 2rem 0 1.1rem;
}
.section-header h2 {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: var(--text);
    margin: 0;
}
.section-header .dot {
    width: 8px; height: 8px;
    background: var(--accent);
    border-radius: 50%;
    flex-shrink: 0;
}

/* ── Chart cards ── */
.chart-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.4rem;
}
.chart-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 1rem;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 2rem 0 !important; }

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border-radius: var(--radius);
    overflow: hidden;
    border: 1px solid var(--border);
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: var(--surface);
    border: 1px solid var(--border) !important;
    border-radius: var(--radius) !important;
}

/* ── Success / info boxes ── */
[data-testid="stAlert"] {
    border-radius: 8px;
    border: none;
}

/* ── View pill tabs ── */
.view-badge {
    display: inline-block;
    background: var(--accent);
    color: #0d0f14;
    font-family: 'Syne', sans-serif;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0.25rem 0.75rem;
    border-radius: 99px;
    margin-bottom: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

# ── MATPLOTLIB DARK THEME ──────────────────────────────────────────────────────
ACCENT  = "#f0c040"
ACCENT2 = "#e05a5a"
ACCENT3 = "#5ab4e0"
MUTED   = "#6b7280"
BG      = "#13161e"
SURFACE = "#1a1e2a"
TEXT    = "#e8eaf0"
GRID    = "#252a38"

mpl.rcParams.update({
    "figure.facecolor":  BG,
    "axes.facecolor":    BG,
    "axes.edgecolor":    GRID,
    "axes.labelcolor":   MUTED,
    "axes.titlecolor":   TEXT,
    "xtick.color":       MUTED,
    "ytick.color":       MUTED,
    "grid.color":        GRID,
    "grid.linewidth":    0.6,
    "text.color":        TEXT,
    "font.family":       "sans-serif",
    "axes.spines.top":   False,
    "axes.spines.right": False,
    "axes.spines.left":  False,
    "axes.grid":         True,
    "axes.axisbelow":    True,
    "figure.dpi":        130,
})

PALETTE = [ACCENT, ACCENT2, ACCENT3, "#a78bfa", "#34d399", "#fb923c", "#f472b6"]

# ── LOAD DATA ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("shopping_behavior.csv")
    return df

df = load_data()

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-brand">🛍 ShopViz</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Behaviour Analytics</div>', unsafe_allow_html=True)

    st.markdown('<div class="filter-label">Analysis View</div>', unsafe_allow_html=True)
    analysis_type = st.selectbox(
        "", ["Overview", "Category Analysis", "Trends", "Age vs Spending"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown('<div class="filter-label">Filters</div>', unsafe_allow_html=True)

    category_list = ["All"] + sorted(df["Category"].unique().tolist())
    gender_list   = ["All"] + sorted(df["Gender"].unique().tolist())
    payment_list  = ["All"] + sorted(df["Payment Method"].unique().tolist())
    freq_list     = ["All"] + sorted(df["Frequency of Purchases"].unique().tolist())

    selected_category = st.selectbox("Category",         category_list)
    selected_gender   = st.selectbox("Gender",           gender_list)
    selected_payment  = st.selectbox("Payment Method",   payment_list)
    selected_freq     = st.selectbox("Shopping Frequency", freq_list)

    min_age, max_age = int(df["Age"].min()), int(df["Age"].max())
    age_range = st.slider("Age Range", min_age, max_age, (min_age, max_age))

    st.markdown("---")
    st.markdown(f'<p style="font-size:0.72rem;color:{MUTED};">Loaded {len(df):,} records total</p>', unsafe_allow_html=True)

# ── FILTER ────────────────────────────────────────────────────────────────────
fdf = df.copy()
if selected_category != "All": fdf = fdf[fdf["Category"] == selected_category]
if selected_gender   != "All": fdf = fdf[fdf["Gender"]   == selected_gender]
if selected_payment  != "All": fdf = fdf[fdf["Payment Method"] == selected_payment]
if selected_freq     != "All": fdf = fdf[fdf["Frequency of Purchases"] == selected_freq]
fdf = fdf[(fdf["Age"] >= age_range[0]) & (fdf["Age"] <= age_range[1])]

# ── DERIVED STATS ─────────────────────────────────────────────────────────────
total_purchase   = fdf["Purchase Amount (USD)"].sum()
avg_purchase     = fdf["Purchase Amount (USD)"].mean() if len(fdf) > 0 else 0
total_rows       = fdf.shape[0]
unique_customers = fdf["Customer ID"].nunique()

# ── PAGE HEADER ───────────────────────────────────────────────────────────────
st.markdown(
    '<p class="page-title">Shopping <span>Behaviour</span></p>',
    unsafe_allow_html=True
)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

# SVG icons — clean monochrome, consistent style
SVG_REVENUE = '<svg viewBox="0 0 24 24" fill="none" stroke="#f0c040" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v2m0 8v2M9 9h4.5a1.5 1.5 0 0 1 0 3h-3a1.5 1.5 0 0 0 0 3H15"/></svg>'
SVG_AVG     = '<svg viewBox="0 0 24 24" fill="none" stroke="#f0c040" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h18M3 6l4 6-4 6M21 6l-4 6 4 6"/></svg>'
SVG_TXN     = '<svg viewBox="0 0 24 24" fill="none" stroke="#f0c040" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M9 7h6M9 11h6M9 15h4"/></svg>'
SVG_USERS   = '<svg viewBox="0 0 24 24" fill="none" stroke="#f0c040" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="7" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="18" cy="8" r="2.5"/><path d="M21 20c0-2.8-1.6-5-4-5.5"/></svg>'

kpi_data = [
    (c1, "Total Revenue",      f"${total_purchase:,.0f}", SVG_REVENUE),
    (c2, "Avg Order Value",    f"${avg_purchase:,.2f}",   SVG_AVG),
    (c3, "Total Transactions", f"{total_rows:,}",         SVG_TXN),
    (c4, "Unique Customers",   f"{unique_customers:,}",   SVG_USERS),
]

for col, label, value, icon_svg in kpi_data:
    with col:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">{icon_svg}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── VIEW BADGE ────────────────────────────────────────────────────────────────
st.markdown(f'<span class="view-badge">◈ {analysis_type}</span>', unsafe_allow_html=True)

# ── HELPER: FIGURE WRAPPER ────────────────────────────────────────────────────
def make_fig(w=6, h=3.6):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    return fig, ax

def styled_bar(ax, labels, values, horizontal=False):
    colors = [ACCENT if i == 0 else PALETTE[i % len(PALETTE)]
              for i in range(len(values))]
    if horizontal:
        bars = ax.barh(labels, values, color=colors, height=0.6)
        ax.invert_yaxis()
    else:
        bars = ax.bar(labels, values, color=colors, width=0.6)
    for bar in bars:
        bar.set_linewidth(0)
    return bars

# ── OVERVIEW ─────────────────────────────────────────────────────────────────
if analysis_type == "Overview":
    col1, col2 = st.columns([1.4, 1])

    with col1:
        st.markdown('<div class="chart-card"><p class="chart-title">Purchases by Category</p>', unsafe_allow_html=True)
        cat_counts = fdf["Category"].value_counts()
        fig, ax = make_fig(7, 3.8)
        styled_bar(ax, cat_counts.index, cat_counts.values)
        ax.set_xlabel("Category", labelpad=8)
        ax.set_ylabel("Count", labelpad=8)
        plt.xticks(rotation=20, ha='right')
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="chart-card"><p class="chart-title">Gender Split</p>', unsafe_allow_html=True)
        gender_counts = fdf["Gender"].value_counts()
        fig, ax = make_fig(4.5, 3.8)
        wedges, texts, autotexts = ax.pie(
            gender_counts.values,
            labels=gender_counts.index,
            autopct="%1.0f%%",
            colors=[ACCENT, ACCENT2, ACCENT3],
            wedgeprops=dict(linewidth=2, edgecolor=BG),
            startangle=90,
        )
        for t in texts: t.set_color(TEXT)
        for a in autotexts: a.set_color(BG); a.set_fontweight("bold")
        ax.set_facecolor(BG)
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header"><div class="dot"></div><h2>Raw Data Preview</h2></div>', unsafe_allow_html=True)
    st.dataframe(fdf.head(20), use_container_width=True, hide_index=True)

# ── CATEGORY ANALYSIS ─────────────────────────────────────────────────────────
elif analysis_type == "Category Analysis":
    left, right = st.columns(2)

    with left:
        st.markdown('<div class="chart-card"><p class="chart-title">Purchases by Category</p>', unsafe_allow_html=True)
        cat_counts = fdf["Category"].value_counts()
        fig, ax = make_fig(6, 4)
        styled_bar(ax, cat_counts.index, cat_counts.values)
        ax.set_xlabel("Category", labelpad=8)
        ax.set_ylabel("Count", labelpad=8)
        plt.xticks(rotation=25, ha='right')
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="chart-card"><p class="chart-title">Top 10 Items Purchased</p>', unsafe_allow_html=True)
        top_items = fdf["Item Purchased"].value_counts().head(10)
        fig, ax = make_fig(6, 4)
        styled_bar(ax, top_items.index, top_items.values, horizontal=True)
        ax.set_xlabel("Count", labelpad=8)
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header"><div class="dot"></div><h2>Revenue by Category</h2></div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-card"><p class="chart-title">Total Spend per Category</p>', unsafe_allow_html=True)
    rev_cat = fdf.groupby("Category")["Purchase Amount (USD)"].sum().sort_values(ascending=False)
    fig, ax = make_fig(12, 3.5)
    bars = styled_bar(ax, rev_cat.index, rev_cat.values)
    ax.set_ylabel("Revenue (USD)", labelpad=8)
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    st.pyplot(fig)
    st.markdown('</div>', unsafe_allow_html=True)

# ── TRENDS ────────────────────────────────────────────────────────────────────
elif analysis_type == "Trends":
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="chart-card"><p class="chart-title">Avg Purchase Amount by Age</p>', unsafe_allow_html=True)
        age_trend = fdf.groupby("Age")["Purchase Amount (USD)"].mean()
        fig, ax = make_fig(6, 4)
        ax.plot(age_trend.index, age_trend.values, color=ACCENT, linewidth=2.2, zorder=3)
        ax.fill_between(age_trend.index, age_trend.values, alpha=0.12, color=ACCENT)
        ax.scatter(age_trend.index, age_trend.values, color=ACCENT, s=18, zorder=4, linewidths=0)
        ax.set_xlabel("Age", labelpad=8)
        ax.set_ylabel("Avg Purchase (USD)", labelpad=8)
        ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-card"><p class="chart-title">Purchases by Frequency</p>', unsafe_allow_html=True)
        freq_trend = fdf["Frequency of Purchases"].value_counts().sort_values(ascending=False)
        fig, ax = make_fig(6, 4)
        styled_bar(ax, freq_trend.index, freq_trend.values)
        ax.set_xlabel("Frequency", labelpad=8)
        ax.set_ylabel("Count", labelpad=8)
        plt.xticks(rotation=25, ha='right')
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # Payment method breakdown
    st.markdown('<div class="section-header"><div class="dot"></div><h2>Payment Methods</h2></div>', unsafe_allow_html=True)
    st.markdown('<div class="chart-card"><p class="chart-title">Purchase Count by Payment Method</p>', unsafe_allow_html=True)
    pay_counts = fdf["Payment Method"].value_counts()
    fig, ax = make_fig(12, 3.4)
    styled_bar(ax, pay_counts.index, pay_counts.values)
    ax.set_ylabel("Count", labelpad=8)
    plt.tight_layout()
    st.pyplot(fig)
    st.markdown('</div>', unsafe_allow_html=True)

# ── AGE VS SPENDING ───────────────────────────────────────────────────────────
elif analysis_type == "Age vs Spending":
    st.markdown('<div class="chart-card"><p class="chart-title">Scatter — Age vs Purchase Amount</p>', unsafe_allow_html=True)
    fig, ax = make_fig(13, 5)

    # Color-code by gender if available
    if "Gender" in fdf.columns:
        gender_map = {g: c for g, c in zip(fdf["Gender"].unique(), [ACCENT, ACCENT2, ACCENT3])}
        for gender, grp in fdf.groupby("Gender"):
            ax.scatter(grp["Age"], grp["Purchase Amount (USD)"],
                       c=gender_map.get(gender, MUTED), alpha=0.55,
                       s=22, linewidths=0, label=gender, zorder=3)
        ax.legend(frameon=False, labelcolor=TEXT, fontsize=9)
    else:
        ax.scatter(fdf["Age"], fdf["Purchase Amount (USD)"],
                   color=ACCENT, alpha=0.5, s=22, linewidths=0, zorder=3)

    ax.set_xlabel("Age", labelpad=8)
    ax.set_ylabel("Purchase Amount (USD)", labelpad=8)
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.tight_layout()
    st.pyplot(fig)
    st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="chart-card"><p class="chart-title">Avg Spend by Age Bracket</p>', unsafe_allow_html=True)
        bins   = [0, 25, 35, 45, 60, 100]
        labels = ["≤25", "26–35", "36–45", "46–60", "60+"]
        temp   = fdf.copy()
        temp["Age Group"] = pd.cut(temp["Age"], bins=bins, labels=labels)
        age_grp = temp.groupby("Age Group", observed=False)["Purchase Amount (USD)"].mean()
        fig, ax = make_fig(6, 3.8)
        styled_bar(ax, age_grp.index.astype(str), age_grp.values)
        ax.set_ylabel("Avg (USD)", labelpad=8)
        ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
        plt.tight_layout()
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        with st.expander("Insights & Interpretation"):
            st.markdown("""
            - **Scatter clusters** reveal which age groups dominate high-value purchases.
            - **Colour encoding** by gender surfaces demographic spending patterns at a glance.
            - Use the sidebar **Age Range** slider to zoom in on any cohort.
            - Combine with **Category** filter to find the top-spending segment per product line.
            """)

# ── FOOTER TABLE ─────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("Purchase Count by Gender × Age Group"):
    bins   = [0, 18, 25, 35, 45, 60, 100]
    labels = ["0–18", "19–25", "26–35", "36–45", "46–60", "60+"]
    temp   = fdf.copy()
    temp["Age Group"] = pd.cut(temp["Age"], bins=bins, labels=labels)
    pivot  = temp.pivot_table(
        index="Age Group", columns="Gender",
        values="Customer ID", aggfunc="count"
    ).fillna(0).astype(int)
    st.dataframe(pivot, use_container_width=True)

st.markdown(
    f'<p style="text-align:center;font-size:0.72rem;color:{MUTED};margin-top:3rem;">'
    'ShopViz · Built with Streamlit · Data reflects current filter selection'
    '</p>',
    unsafe_allow_html=True
)