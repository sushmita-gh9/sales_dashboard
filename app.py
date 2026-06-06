import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');
    html, body, [class*="css"] { font-family: 'Space Grotesk', sans-serif; }
    .stApp { background-color: #0d1117; color: #e6edf3; }
    section[data-testid="stSidebar"] { background-color: #161b22; border-right: 1px solid #30363d; }
    section[data-testid="stSidebar"] * { color: #e6edf3 !important; }
    .kpi-card {
        background: linear-gradient(135deg, #161b22 0%, #1c2128 100%);
        border: 1px solid #30363d; border-radius: 12px;
        padding: 20px 24px; margin-bottom: 8px;
        position: relative; overflow: hidden;
    }
    .kpi-card::before { content:''; position:absolute; top:0; left:0; right:0; height:3px; }
    .kpi-revenue::before { background: linear-gradient(90deg, #3fb950, #56d364); }
    .kpi-orders::before  { background: linear-gradient(90deg, #58a6ff, #79c0ff); }
    .kpi-aov::before     { background: linear-gradient(90deg, #e3b341, #f0c060); }
    .kpi-return::before  { background: linear-gradient(90deg, #f85149, #ff7b72); }
    .kpi-label { font-size:11px; font-weight:600; letter-spacing:1.5px; text-transform:uppercase; color:#8b949e; margin-bottom:8px; }
    .kpi-value { font-family:'JetBrains Mono',monospace; font-size:20px; font-weight:600; color:#e6edf3; line-height:1.2; }
    .kpi-delta { font-size:12px; margin-top:6px; font-weight:500; }
    .kpi-delta.up { color:#3fb950; } .kpi-delta.down { color:#f85149; }
    .section-header { font-size:13px; font-weight:700; letter-spacing:2px; text-transform:uppercase; color:#8b949e; padding-bottom:8px; margin-bottom:16px; border-bottom:1px solid #21262d; }
    .chart-wrap { background:#161b22; border:1px solid #30363d; border-radius:12px; padding:4px; margin-bottom:16px; }
    .drill-header { background:#1c2128; border:1px solid #388bfd44; border-radius:10px; padding:14px 20px; margin-bottom:12px; font-size:14px; color:#79c0ff; font-weight:600; }
    .stTabs [data-baseweb="tab-list"] { background:#161b22; border-radius:8px; border:1px solid #30363d; }
    .stTabs [data-baseweb="tab"] { color:#8b949e; font-weight:500; }
    .stTabs [aria-selected="true"] { color:#58a6ff !important; }
    hr { border-color:#21262d; }
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore.csv", parse_dates=["Order Date", "Ship Date"])
    df["Year"]        = df["Order Date"].dt.year
    df["YearMonth"]   = df["Order Date"].dt.to_period("M").astype(str)
    df["Quarter"]     = df["Order Date"].dt.to_period("Q").astype(str)
    df["Return Flag"] = df["Profit"] < 0
    return df

df = load_data()

# ── Theme helper ──────────────────────────────────────────────────────────────
C_BLUE  = "#58a6ff"
C_GREEN = "#3fb950"
C_GOLD  = "#e3b341"
C_RED   = "#f85149"
C_SEQ   = [C_BLUE, C_GREEN, C_GOLD, C_RED, "#bc8cff", "#79c0ff", "#56d364", "#d29922", "#ff7b72", "#a371f7"]

def apply_theme(fig, title="", height=350, margin=None, extra=None):
    """Apply dark theme to any plotly figure without keyword conflicts."""
    m = margin or dict(t=50, b=30, l=10, r=10)
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_family="Space Grotesk",
        font_color="#8b949e",
        font_size=12,
        title_text=title,
        title_font_color="#e6edf3",
        title_font_size=15,
        title_x=0.01,
        height=height,
        margin=m,
        legend_bgcolor="rgba(0,0,0,0)",
        legend_font_color="#8b949e",
    )
    fig.update_xaxes(gridcolor="#21262d", zerolinecolor="#21262d", tickfont_color="#8b949e")
    fig.update_yaxes(gridcolor="#21262d", zerolinecolor="#21262d", tickfont_color="#8b949e")
    if extra:
        fig.update_layout(**extra)
    return fig

def chart(fig):
    st.markdown('<div class="chart-wrap">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div style="padding:8px 0 20px"><span style="font-size:20px">📊</span> <span style="font-weight:700;font-size:16px;color:#e6edf3">Sales Dashboard</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🔽 Filters</div>', unsafe_allow_html=True)

    years_avail = sorted(df["Year"].unique())
    sel_years   = st.multiselect("📅 Year",     years_avail,                  default=years_avail)
    sel_cats    = st.multiselect("🏷️ Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
    sel_regs    = st.multiselect("🗺️ Region",   sorted(df["Region"].unique()),   default=sorted(df["Region"].unique()))
    sel_segs    = st.multiselect("👥 Segment",  sorted(df["Segment"].unique()),  default=sorted(df["Segment"].unique()))

    st.markdown("---")
    st.markdown('<p style="font-size:12px;color:#8b949e;line-height:1.6">Built with Streamlit & Plotly<br>Superstore Sales · 9,994 orders<br>2019–2022</p>', unsafe_allow_html=True)

# ── Filter ────────────────────────────────────────────────────────────────────
def safe(lst, avail): return lst if lst else avail

fdf = df[
    df["Year"].isin(safe(sel_years, years_avail)) &
    df["Category"].isin(safe(sel_cats, sorted(df["Category"].unique()))) &
    df["Region"].isin(safe(sel_regs, sorted(df["Region"].unique()))) &
    df["Segment"].isin(safe(sel_segs, sorted(df["Segment"].unique())))
].copy()

# ── KPIs ──────────────────────────────────────────────────────────────────────
total_rev   = fdf["Sales"].sum()
total_ord   = fdf["Order ID"].nunique()
avg_ov      = fdf.groupby("Order ID")["Sales"].sum().mean()
ret_rate    = fdf["Return Flag"].mean() * 100
profit_mg   = (fdf["Profit"].sum() / total_rev * 100) if total_rev else 0

def yoy(col):
    sy = sorted(safe(sel_years, years_avail))
    if len(sy) >= 2:
        cur  = fdf[fdf["Year"] == sy[-1]][col].sum()
        prev = fdf[fdf["Year"] == sy[-2]][col].sum()
        if prev: return (cur - prev) / prev * 100
    return None

def delta_html(v, sfx="%", inv=False):
    if v is None: return ""
    icon = "▲" if v >= 0 else "▼"
    cls  = ("down" if inv else "up") if v >= 0 else ("up" if inv else "down")
    return f'<div class="kpi-delta {cls}">{icon} {abs(v):.1f}{sfx} vs prev year</div>'

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div style="font-size:26px;font-weight:700;color:#e6edf3;letter-spacing:-0.5px">📊 Sales Performance Dashboard</div>', unsafe_allow_html=True)
st.markdown(f'<div style="font-size:13px;color:#8b949e;margin-top:2px">Superstore Retail Analytics &nbsp;|&nbsp; <span style="color:#3fb950">{len(fdf):,} orders filtered</span></div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

k1,k2,k3,k4,k5 = st.columns(5)
for col, cls, lbl, val, dlt in [
    (k1,"kpi-revenue","Total Revenue",   f"${total_rev:,.0f}",  delta_html(yoy("Sales"))),
    (k2,"kpi-orders", "Total Orders",    f"{total_ord:,}",      ""),
    (k3,"kpi-aov",    "Avg Order Value", f"${avg_ov:,.0f}",     ""),
    (k4,"kpi-return", "Return Rate",     f"{ret_rate:.1f}%",    ""),
    (k5,"kpi-revenue","Profit Margin",   f"{profit_mg:.1f}%",   delta_html(yoy("Profit"))),
]:
    with col:
        st.markdown(f'<div class="kpi-card {cls}"><div class="kpi-label">{lbl}</div><div class="kpi-value">{val}</div>{dlt}</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["📈 Trends", "🏆 Products", "🗺️ Regions", "🔍 Drill-Through"])

# ════ TAB 1 — TRENDS ══════════════════════════════════════════════════════════
with tab1:
    c1, c2 = st.columns([3, 2])

    with c1:
        monthly = fdf.groupby("YearMonth").agg(Revenue=("Sales","sum"), Profit=("Profit","sum")).reset_index().sort_values("YearMonth")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=monthly["YearMonth"], y=monthly["Revenue"], name="Revenue",
            line=dict(color=C_BLUE, width=2.5), fill="tozeroy", fillcolor="rgba(88,166,255,0.08)",
            hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>"))
        fig.add_trace(go.Scatter(x=monthly["YearMonth"], y=monthly["Profit"], name="Profit",
            line=dict(color=C_GREEN, width=2.5),
            hovertemplate="<b>%{x}</b><br>Profit: $%{y:,.0f}<extra></extra>"))
        apply_theme(fig, "Monthly Revenue & Profit Trend", height=320,
                    extra=dict(hovermode="x unified",
                               legend=dict(bgcolor="rgba(0,0,0,0)", font_color="#8b949e", orientation="h", y=1.12),
                               xaxis_tickangle=45))
        fig.update_yaxes(tickprefix="$")
        chart(fig)

    with c2:
        seg_ship = fdf.groupby(["Segment","Ship Mode"])["Sales"].sum().reset_index()
        pivot    = seg_ship.pivot(index="Segment", columns="Ship Mode", values="Sales").fillna(0)
        fig = px.imshow(pivot, text_auto=".2s",
                        color_continuous_scale=[[0,"#161b22"],[0.5,"#1f6feb"],[1,C_BLUE]])
        apply_theme(fig, "Revenue: Segment × Ship Mode", height=320)
        fig.update_layout(coloraxis_showscale=False)
        fig.update_traces(textfont_color="#e6edf3", textfont_size=11)
        chart(fig)

    qtr_cat = fdf.groupby(["Quarter","Category"])["Sales"].sum().reset_index()
    fig = px.bar(qtr_cat, x="Quarter", y="Sales", color="Category",
                 color_discrete_sequence=[C_BLUE, C_GREEN, C_GOLD],
                 barmode="group", labels={"Sales":"Revenue ($)"})
    apply_theme(fig, "Quarterly Revenue by Category", height=280,
                extra=dict(bargap=0.15, bargroupgap=0.05,
                           legend=dict(bgcolor="rgba(0,0,0,0)", font_color="#8b949e", orientation="h", y=1.1),
                           xaxis_tickangle=45))
    fig.update_yaxes(tickprefix="$")
    chart(fig)

# ════ TAB 2 — PRODUCTS ════════════════════════════════════════════════════════
with tab2:
    ca, cb = st.columns(2)

    with ca:
        top10 = fdf.groupby("Product Name")["Sales"].sum().nlargest(10).reset_index().sort_values("Sales")
        top10["short"] = top10["Product Name"].str[:30] + "…"
        fig = px.bar(top10, x="Sales", y="short", orientation="h",
                     color="Sales", color_continuous_scale=[[0,"#1c2128"],[1,C_BLUE]],
                     labels={"Sales":"Revenue ($)","short":""}, text="Sales")
        fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside", textfont_color="#8b949e", textfont_size=10)
        apply_theme(fig, "Top 10 Products by Revenue", height=400, margin=dict(t=50,b=20,l=10,r=90))
        fig.update_layout(coloraxis_showscale=False)
        fig.update_xaxes(tickprefix="$")
        chart(fig)

    with cb:
        sub_p = fdf.groupby(["Sub-Category","Category"]).agg(Sales=("Sales","sum"), Profit=("Profit","sum"), Orders=("Order ID","nunique")).reset_index()
        fig = px.scatter(sub_p, x="Sales", y="Profit", size="Orders", color="Category",
                         text="Sub-Category", color_discrete_sequence=[C_BLUE, C_GREEN, C_GOLD],
                         labels={"Sales":"Revenue ($)","Profit":"Profit ($)"}, size_max=45)
        fig.update_traces(textposition="top center", textfont_size=9, textfont_color="#8b949e")
        apply_theme(fig, "Sub-Category: Sales vs Profit", height=400,
                    extra=dict(legend=dict(bgcolor="rgba(0,0,0,0)", font_color="#8b949e", orientation="h", y=1.1)))
        fig.update_xaxes(tickprefix="$")
        fig.update_yaxes(tickprefix="$")
        chart(fig)

    cc, cd = st.columns(2)
    with cc:
        cat_s = fdf.groupby("Category")["Sales"].sum().reset_index()
        fig = px.pie(cat_s, names="Category", values="Sales", hole=0.55,
                     color_discrete_sequence=[C_BLUE, C_GREEN, C_GOLD])
        fig.update_traces(textposition="outside", textinfo="label+percent", textfont_color="#8b949e", textfont_size=11)
        apply_theme(fig, "Revenue Share by Category", height=320)
        fig.update_layout(showlegend=False)
        chart(fig)

    with cd:
        loss = fdf.groupby("Sub-Category")["Profit"].sum().nsmallest(8).reset_index().sort_values("Profit")
        fig = px.bar(loss, x="Profit", y="Sub-Category", orientation="h",
                     color="Profit", color_continuous_scale=[[0,C_RED],[0.5,"#3d1f20"],[1,"#21262d"]],
                     labels={"Profit":"Profit ($)"})
        apply_theme(fig, "Bottom Sub-Categories by Profit", height=320)
        fig.update_layout(coloraxis_showscale=False)
        fig.update_xaxes(tickprefix="$")
        chart(fig)

# ════ TAB 3 — REGIONS ═════════════════════════════════════════════════════════
with tab3:
    cm, cr = st.columns([3, 2])

    with cm:
        state_s = fdf.groupby("State").agg(Revenue=("Sales","sum"), Profit=("Profit","sum"), Orders=("Order ID","nunique")).reset_index()
        state_s["Profit Margin"] = (state_s["Profit"] / state_s["Revenue"] * 100).round(1)
        fig = px.choropleth(state_s, locations="State", locationmode="USA-states", color="Revenue",
                            color_continuous_scale=[[0,"#161b22"],[0.3,"#1f6feb"],[0.7,"#388bfd"],[1,C_BLUE]],
                            scope="usa", hover_data={"Revenue":":$,.0f","Profit":":$,.0f","Orders":True,"Profit Margin":":.1f"})
        apply_theme(fig, "Revenue by State", height=380, margin=dict(t=50,b=0,l=0,r=0))
        fig.update_layout(geo=dict(bgcolor="rgba(0,0,0,0)", lakecolor="#0d1117", landcolor="#161b22", subunitcolor="#30363d"))
        chart(fig)

    with cr:
        reg_k = fdf.groupby("Region").agg(Revenue=("Sales","sum"), Profit=("Profit","sum"), Orders=("Order ID","nunique")).reset_index().sort_values("Revenue", ascending=False)
        reg_k["Margin"] = (reg_k["Profit"] / reg_k["Revenue"] * 100).round(1)

        fig = px.bar(reg_k, x="Region", y=["Revenue","Profit"],
                     color_discrete_map={"Revenue":C_BLUE,"Profit":C_GREEN},
                     barmode="group", labels={"value":"$","variable":"Metric"})
        apply_theme(fig, "Region: Revenue vs Profit", height=250,
                    extra=dict(legend=dict(bgcolor="rgba(0,0,0,0)", font_color="#8b949e", orientation="h", y=1.15)))
        fig.update_yaxes(tickprefix="$")
        chart(fig)

        colors_r = [C_GREEN if m > 0 else C_RED for m in reg_k["Margin"]]
        fig2 = go.Figure(go.Bar(x=reg_k["Margin"], y=reg_k["Region"], orientation="h",
                                marker_color=colors_r, text=[f"{m}%" for m in reg_k["Margin"]],
                                textposition="outside", textfont_color="#8b949e"))
        apply_theme(fig2, "Profit Margin by Region", height=180, margin=dict(t=50,b=20,l=10,r=50))
        fig2.update_xaxes(ticksuffix="%")
        chart(fig2)

    reg_cat  = fdf.groupby(["Region","Category"])["Sales"].sum().reset_index()
    pivot_rc = reg_cat.pivot(index="Region", columns="Category", values="Sales").fillna(0)
    fig = px.imshow(pivot_rc, text_auto=".2s",
                    color_continuous_scale=[[0,"#161b22"],[0.5,"#1f6feb"],[1,C_BLUE]], aspect="auto")
    apply_theme(fig, "Revenue Heatmap: Region × Category", height=220)
    fig.update_layout(coloraxis_showscale=False)
    fig.update_traces(textfont_color="#e6edf3", textfont_size=12)
    chart(fig)

# ════ TAB 4 — DRILL-THROUGH ═══════════════════════════════════════════════════
with tab4:
    st.markdown("#### 🔍 Drill-Through: Region → Individual Orders")

    d1, d2, d3 = st.columns(3)
    with d1: drill_reg   = st.selectbox("Select Region",   sorted(fdf["Region"].unique()))
    with d2:
        states = sorted(fdf[fdf["Region"]==drill_reg]["State"].unique())
        drill_state = st.selectbox("Select State", ["All"] + states)
    with d3: drill_cat = st.selectbox("Category", ["All"] + sorted(fdf["Category"].unique()))

    ddf = fdf[fdf["Region"]==drill_reg].copy()
    if drill_state != "All": ddf = ddf[ddf["State"]==drill_state]
    if drill_cat   != "All": ddf = ddf[ddf["Category"]==drill_cat]

    m1,m2,m3,m4 = st.columns(4)
    for col, lbl, val, clr in [
        (m1,"Region Revenue",f"${ddf['Sales'].sum():,.0f}",  C_BLUE),
        (m2,"Orders",        f"{ddf['Order ID'].nunique():,}",C_GREEN),
        (m3,"Total Profit",  f"${ddf['Profit'].sum():,.0f}", C_GOLD if ddf['Profit'].sum()>=0 else C_RED),
        (m4,"Avg Discount",  f"{ddf['Discount'].mean()*100:.1f}%", C_BLUE),
    ]:
        with col:
            st.markdown(f'<div style="background:#161b22;border:1px solid #30363d;border-radius:8px;padding:12px 16px;border-top:2px solid {clr}"><div style="font-size:10px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#8b949e">{lbl}</div><div style="font-family:JetBrains Mono,monospace;font-size:22px;font-weight:600;color:#e6edf3;margin-top:4px">{val}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    e1, e2 = st.columns([2,1])

    with e1:
        top_r = ddf.groupby("Product Name")["Sales"].sum().nlargest(8).reset_index().sort_values("Sales")
        top_r["short"] = top_r["Product Name"].str[:28] + "…"
        fig = px.bar(top_r, x="Sales", y="short", orientation="h",
                     color="Sales", color_continuous_scale=[[0,"#161b22"],[1,C_GREEN]],
                     labels={"Sales":"Revenue ($)","short":""})
        apply_theme(fig, f"Top Products — {drill_reg}", height=320)
        fig.update_layout(coloraxis_showscale=False)
        fig.update_xaxes(tickprefix="$")
        chart(fig)

    with e2:
        ship_r = ddf["Ship Mode"].value_counts().reset_index()
        ship_r.columns = ["Ship Mode","Count"]
        fig = px.pie(ship_r, names="Ship Mode", values="Count", hole=0.5,
                     color_discrete_sequence=C_SEQ)
        fig.update_traces(textinfo="label+percent", textfont_color="#8b949e", textfont_size=10)
        apply_theme(fig, "Ship Mode Distribution", height=320)
        fig.update_layout(showlegend=False)
        chart(fig)

    st.markdown('<div class="section-header" style="margin-top:8px">📋 Individual Orders</div>', unsafe_allow_html=True)
    search = st.text_input("🔎 Search orders (Product / Customer / Order ID)", placeholder="e.g. Belkin, Customer-42…")

    cols = ["Order ID","Order Date","Customer Name","State","Category","Sub-Category","Product Name","Quantity","Sales","Discount","Profit","Ship Mode"]
    disp = ddf[cols].copy()
    disp["Order Date"] = disp["Order Date"].dt.strftime("%Y-%m-%d")
    disp["Sales"]      = disp["Sales"].round(2)
    disp["Profit"]     = disp["Profit"].round(2)
    disp["Discount"]   = (disp["Discount"]*100).round(0).astype(int).astype(str) + "%"

    if search:
        disp = disp[disp.apply(lambda r: r.astype(str).str.contains(search, case=False).any(), axis=1)]

    suffix = f" › {drill_state}" if drill_state != "All" else ""
    suffix += f" › {drill_cat}" if drill_cat != "All" else ""
    st.markdown(f'<div class="drill-header">Showing <b>{len(disp):,}</b> orders for <b>{drill_reg}</b>{suffix}</div>', unsafe_allow_html=True)

    st.dataframe(
        disp.sort_values("Sales", ascending=False).head(200),
        use_container_width=True, height=380,
        column_config={
            "Sales":      st.column_config.NumberColumn("Sales ($)",  format="$%.2f"),
            "Profit":     st.column_config.NumberColumn("Profit ($)", format="$%.2f"),
            "Order Date": st.column_config.TextColumn("Order Date"),
        },
        hide_index=True,
    )

st.markdown("---")
st.markdown('<div style="display:flex;justify-content:space-between;font-size:11px;color:#8b949e;padding:8px 0"><span>📊 Sales Performance Dashboard · Streamlit + Plotly</span><span>Superstore Sales · 9,994 orders · 2019–2022</span></div>', unsafe_allow_html=True)