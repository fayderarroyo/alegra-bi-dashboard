import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from sklearn.linear_model import LinearRegression
import numpy as np

# =============================================
# CONFIGURACIÓN DE PÁGINA
# =============================================
st.set_page_config(
    layout="wide",
    page_title="Paridad de Género en el Poder Político · Alegra BI",
    page_icon="⚖️",
    initial_sidebar_state="collapsed"
)

# =============================================
# CSS GLOBAL - Light SaaS / Pastel Aesthetic
# =============================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Inter', sans-serif !important;
    background-color: #F8FAFD !important;
    color: #1E293B !important;
}
#MainMenu, header[data-testid="stHeader"], footer { display: none !important; }
[data-testid="collapsedControl"] { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }

/* ----- HEADER ----- */
.main-header {
    background: linear-gradient(135deg, #EFF6FF 0%, #FFF0F5 50%, #F0FFF4 100%);
    border-bottom: 1px solid #E2E8F0;
    padding: 28px 40px 20px 40px;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
}
.main-title { font-size: 2rem; font-weight: 800; color: #1E293B; line-height: 1.2; margin: 0 0 4px 0; }
.main-subtitle { font-size: 1.05rem; font-weight: 600; color: #475569; margin: 0 0 4px 0; }
.main-description { font-size: 0.85rem; color: #94A3B8; margin: 0; }
.header-actions { display: flex; flex-direction: column; align-items: flex-end; gap: 10px; }
.badge-analyst {
    background: white; border: 1px solid #E2E8F0; border-radius: 999px;
    padding: 6px 14px; font-size: 0.82rem; font-weight: 500; color: #475569;
    display: flex; align-items: center; gap: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}
.btn-download {
    background: white; border: 1px solid #CBD5E1; border-radius: 8px;
    padding: 7px 16px; font-size: 0.82rem; font-weight: 500; color: #475569;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}

/* ----- LEFT SIDEBAR ----- */
.left-sidebar {
    width: 280px; min-width: 280px;
    background: white; border-right: 1px solid #E2E8F0;
    padding: 24px 20px;
}
.sidebar-title {
    font-size: 0.78rem; font-weight: 700; color: #64748B;
    text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 20px;
}
.concept-card {
    background: #F8FAFD; border: 1px solid #E2E8F0; border-radius: 12px;
    padding: 18px; margin-bottom: 14px;
}
.concept-icon { font-size: 2rem; margin-bottom: 12px; }
.concept-card b { color: #1E293B; font-size: 0.9rem; }
.concept-card p { font-size: 0.82rem; color: #64748B; margin: 6px 0 0 0; line-height: 1.5; }
.concept-card .meta-ideal { margin-top: 10px; font-size: 0.8rem; color: #3B82F6; font-weight: 600; }

/* ----- KPI CARDS ----- */
.kpi-row {
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 14px; margin-bottom: 24px;
}
.kpi-card {
    background: white; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 18px 20px; box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.kpi-card.coral { background: linear-gradient(135deg,#FFF0F0,#FFF5F5); border-color:#FED7D7; }
.kpi-card.blue  { background: linear-gradient(135deg,#EFF6FF,#F0F9FF); border-color:#BFDBFE; }
.kpi-card.green { background: linear-gradient(135deg,#F0FFF4,#F0FDFA); border-color:#BBF7D0; }
.kpi-card.purple{ background: linear-gradient(135deg,#FAF5FF,#F5F3FF); border-color:#DDD6FE; }
.kpi-label { font-size: 0.70rem; font-weight: 700; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.kpi-value { font-size: 2rem; font-weight: 800; color: #1E293B; line-height: 1; margin-bottom: 4px; }
.kpi-value.coral  { color: #EF4444; }
.kpi-value.blue   { color: #2563EB; }
.kpi-value.green  { color: #059669; }
.kpi-value.purple { color: #7C3AED; }
.kpi-trend { font-size: 0.78rem; color: #94A3B8; }
.up   { color: #22C55E; font-weight: 600; }
.down { color: #EF4444; font-weight: 600; }

/* ----- CHART CARDS ----- */
.chart-card {
    background: white; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 22px 24px; box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.chart-title { font-size: 0.9rem; font-weight: 700; color: #1E293B; margin-bottom: 4px; }
.chart-subtitle { font-size: 0.78rem; color: #94A3B8; margin-bottom: 0; }

/* ----- INSIGHT FOOTER ----- */
.insight-card {
    background: white; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 22px 28px; box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.insight-title { font-size: 0.78rem; font-weight: 700; color: #64748B; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px; }
.insight-body { font-size: 0.87rem; color: #334155; line-height: 1.7; }
.insight-body b { color: #1E293B; }

/* ----- Región badge ----- */
.region-badge {
    background: #EFF6FF; border: 1px solid #BFDBFE; border-radius: 8px;
    padding: 8px 12px; margin: 10px 0 20px 0;
    font-size: 0.78rem; font-weight: 600; color: #2563EB;
}

/* Streamlit selectbox */
[data-testid="stSelectbox"] label { font-size:0.78rem !important; font-weight:700 !important; color:#64748B !important; text-transform:uppercase !important; letter-spacing:0.06em !important; }
[data-testid="stSelectbox"] [data-baseweb="select"] > div { 
    border-radius: 10px !important; 
    border: 1px solid #E2E8F0 !important; 
    font-size: 0.88rem !important; 
    background-color: white !important;
    color: #1E293B !important; /* Texto oscuro */
}
[data-testid="stSelectbox"] [data-testid="stMarkdownContainer"] p {
    color: #1E293B !important; /* Asegura que el texto seleccionado sea oscuro */
    font-weight: 600;
}
/* Forzar color de texto dentro del input de búsqueda si existe */
input[data-testid="stSelectbox"] {
    color: #1E293B !important;
}

/* Pulse animation for selector hint */
@keyframes pulse-hint {
    0% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.05); opacity: 0.8; }
    100% { transform: scale(1); opacity: 1; }
}
.selector-hint {
    color: #3B82F6; font-size: 0.8rem; font-weight: 700; 
    margin-bottom: 8px; display: block;
    animation: pulse-hint 2s infinite ease-in-out;
}
</style>
""", unsafe_allow_html=True)

# =============================================
# DICCIONARIOS: ISO3 → ISO2 (banderas) y REGIONES
# =============================================
ISO3_TO_ISO2 = {
    'AFG':'af','ALB':'al','DZA':'dz','AND':'ad','AGO':'ao','ATG':'ag','ARG':'ar','ARM':'am',
    'AUS':'au','AUT':'at','AZE':'az','BHS':'bs','BHR':'bh','BGD':'bd','BRB':'bb','BLR':'by',
    'BEL':'be','BLZ':'bz','BEN':'bj','BTN':'bt','BOL':'bo','BIH':'ba','BWA':'bw','BRA':'br',
    'BRN':'bn','BGR':'bg','BFA':'bf','BDI':'bi','CPV':'cv','KHM':'kh','CMR':'cm','CAN':'ca',
    'CAF':'cf','TCD':'td','CHL':'cl','CHN':'cn','COL':'co','COM':'km','COD':'cd','COG':'cg',
    'CRI':'cr','CIV':'ci','HRV':'hr','CUB':'cu','CYP':'cy','CZE':'cz','DNK':'dk','DJI':'dj',
    'DMA':'dm','DOM':'do','ECU':'ec','EGY':'eg','SLV':'sv','GNQ':'gq','ERI':'er','EST':'ee',
    'SWZ':'sz','ETH':'et','FJI':'fj','FIN':'fi','FRA':'fr','GAB':'ga','GMB':'gm','GEO':'ge',
    'DEU':'de','GHA':'gh','GRC':'gr','GRD':'gd','GTM':'gt','GIN':'gn','GNB':'gw','GUY':'gy',
    'HTI':'ht','HND':'hn','HUN':'hu','ISL':'is','IND':'in','IDN':'id','IRN':'ir','IRQ':'iq',
    'IRL':'ie','ISR':'il','ITA':'it','JAM':'jm','JPN':'jp','JOR':'jo','KAZ':'kz','KEN':'ke',
    'KIR':'ki','KWT':'kw','KGZ':'kg','LAO':'la','LVA':'lv','LBN':'lb','LSO':'ls','LBR':'lr',
    'LBY':'ly','LIE':'li','LTU':'lt','LUX':'lu','MKD':'mk','MDG':'mg','MWI':'mw','MYS':'my',
    'MDV':'mv','MLI':'ml','MLT':'mt','MHL':'mh','MRT':'mr','MUS':'mu','MEX':'mx','FSM':'fm',
    'MDA':'md','MCO':'mc','MNG':'mn','MNE':'me','MAR':'ma','MOZ':'mz','MMR':'mm','NAM':'na',
    'NRU':'nr','NPL':'np','NLD':'nl','NZL':'nz','NIC':'ni','NER':'ne','NGA':'ng','NOR':'no',
    'OMN':'om','PAK':'pk','PLW':'pw','PAN':'pa','PNG':'pg','PRY':'py','PER':'pe','PHL':'ph',
    'POL':'pl','PRT':'pt','QAT':'qa','ROU':'ro','RUS':'ru','RWA':'rw','KNA':'kn','LCA':'lc',
    'VCT':'vc','WSM':'ws','SMR':'sm','STP':'st','SAU':'sa','SEN':'sn','SRB':'rs','SYC':'sc',
    'SLE':'sl','SGP':'sg','SVK':'sk','SVN':'si','SLB':'sb','SOM':'so','ZAF':'za','SSD':'ss',
    'ESP':'es','LKA':'lk','SDN':'sd','SUR':'sr','SWE':'se','CHE':'ch','SYR':'sy','TJK':'tj',
    'TZA':'tz','THA':'th','TLS':'tl','TGO':'tg','TON':'to','TTO':'tt','TUN':'tn','TUR':'tr',
    'TKM':'tm','TUV':'tv','UGA':'ug','UKR':'ua','ARE':'ae','GBR':'gb','USA':'us','URY':'uy',
    'UZB':'uz','VUT':'vu','VEN':'ve','VNM':'vn','YEM':'ye','ZMB':'zm','ZWE':'zw'
}

REGION_MAP = {
    "América Latina & Caribe": [
        "Argentina","Bolivia","Brazil","Chile","Colombia","Costa Rica","Cuba",
        "Dominican Republic","Ecuador","El Salvador","Guatemala","Haiti","Honduras",
        "Jamaica","Mexico","Nicaragua","Panama","Paraguay","Peru","Suriname",
        "Trinidad and Tobago","Uruguay","Venezuela, RB","Belize","Guyana","Barbados",
        "Bahamas, The","Antigua and Barbuda","Grenada","St. Kitts and Nevis",
        "St. Lucia","St. Vincent and the Grenadines"
    ],
    "Europa": [
        "Albania","Austria","Belgium","Bulgaria","Croatia","Cyprus","Czech Republic",
        "Denmark","Estonia","Finland","France","Germany","Greece","Hungary","Iceland",
        "Ireland","Italy","Latvia","Lithuania","Luxembourg","Malta","Netherlands",
        "North Macedonia","Norway","Poland","Portugal","Romania","Serbia",
        "Slovak Republic","Slovenia","Spain","Sweden","Switzerland","Ukraine",
        "United Kingdom","Bosnia and Herzegovina","Moldova","Montenegro","Andorra","Belarus"
    ],
    "Asia Pacífico": [
        "Afghanistan","Australia","Bangladesh","Cambodia","China","Fiji","India",
        "Indonesia","Japan","Kiribati","Korea, Rep.","Lao PDR","Malaysia","Maldives",
        "Marshall Islands","Micronesia, Fed. Sts.","Mongolia","Myanmar","Nauru",
        "Nepal","New Zealand","Pakistan","Palau","Papua New Guinea","Philippines",
        "Samoa","Singapore","Solomon Islands","Sri Lanka","Thailand","Timor-Leste",
        "Tonga","Tuvalu","Vanuatu","Vietnam","Bhutan","Tajikistan","Turkmenistan",
        "Uzbekistan","Azerbaijan","Armenia","Georgia","Kazakhstan","Kyrgyz Republic"
    ],
    "África Subsahariana": [
        "Angola","Benin","Botswana","Burkina Faso","Burundi","Cabo Verde","Cameroon",
        "Chad","Comoros","Congo, Dem. Rep.","Congo, Rep.","Djibouti","Eritrea",
        "Eswatini","Ethiopia","Gabon","Ghana","Guinea","Guinea-Bissau","Kenya",
        "Lesotho","Liberia","Madagascar","Malawi","Mali","Mauritania","Mauritius",
        "Mozambique","Namibia","Niger","Nigeria","Rwanda","Sao Tome and Principe",
        "Senegal","Seychelles","Sierra Leone","South Africa","South Sudan","Sudan",
        "Tanzania","Togo","Uganda","Zambia","Zimbabwe"
    ],
    "Medio Oriente & N. África": [
        "Algeria","Bahrain","Egypt, Arab Rep.","Iran, Islamic Rep.","Iraq","Jordan",
        "Kuwait","Lebanon","Libya","Morocco","Oman","Qatar","Saudi Arabia",
        "Syrian Arab Republic","Tunisia","United Arab Emirates","Yemen, Rep."
    ],
    "América del Norte": ["Canada","United States"]
}

AGGREGATES = {
    "World","Arab World","Caribbean small states","Central Europe and the Baltics",
    "East Asia & Pacific","Euro area","Europe & Central Asia","European Union",
    "Fragile and conflict affected situations","Heavily indebted poor countries (HIPC)",
    "High income","IBRD only","IDA & IBRD total","IDA blend","IDA only","IDA total",
    "Late-demographic dividend","Latin America & Caribbean","Least developed countries",
    "Low & middle income","Low income","Lower middle income","Middle East & North Africa",
    "Middle income","North America","OECD members","Other small states",
    "Post-demographic dividend","Pre-demographic dividend","Small states",
    "South Asia","South Asia (IDA & IBRD)","Sub-Saharan Africa",
    "Sub-Saharan Africa (IDA & IBRD countries)","Sub-Saharan Africa (excluding high income)",
    "Upper middle income"
}

def get_region(country):
    for r, cs in REGION_MAP.items():
        if country in cs:
            return r
    return None

# =============================================
# CARGAR DATOS
# =============================================
@st.cache_data
def load_data():
    df = pd.read_csv("Viz5_August_Female_Political_Representation.csv")
    df.rename(columns={
        "Proportion of seats held by women in national parliaments (%)": "pct",
        "Country Name": "Country"
    }, inplace=True)
    df["pct"] = pd.to_numeric(df["pct"], errors="coerce") * 100
    df.dropna(subset=["pct"], inplace=True)
    return df

df = load_data()
latest_year = int(df["Year"].max())

all_countries = sorted([
    c for c in df["Country"].unique()
    if c not in AGGREGATES
])

# Global stats
world_df = df[df["Country"] == "World"].sort_values("Year")
global_latest = df.loc[(df["Country"] == "World") & (df["Year"] == latest_year), "pct"].values[0]
global_2015   = df.loc[(df["Country"] == "World") & (df["Year"] == 2015), "pct"].values[0]

# Proyección global
X_w = world_df["Year"].values.reshape(-1, 1)
y_w = world_df["pct"].values
lin_w = LinearRegression().fit(X_w, y_w)
global_target_year = int((50 - lin_w.intercept_) / lin_w.coef_[0])

# =============================================
# HEADER
# =============================================
st.markdown(f"""
<div class="main-header">
    <div>
        <p class="main-title">EL LARGO CAMINO HACIA LA PARIDAD:</p>
        <p class="main-subtitle">Brecha de Género en el Poder Político</p>
        <p class="main-description">Análisis Explicativo · Dataset Banco Mundial "Women in Power" (1997–{latest_year})</p>
    </div>
    <div class="header-actions">
        <div class="badge-analyst">👤 BI Analyst · Alegra &nbsp;▾</div>
        <div class="btn-download">⬇ Descargar Reporte</div>
    </div>
</div>
""", unsafe_allow_html=True)

# =============================================
# LAYOUT: Sidebar + Main
# =============================================
col_sidebar, col_main = st.columns([1, 3.8], gap="small")

# =============================================
# SIDEBAR IZQUIERDO
# =============================================
with col_sidebar:
    st.markdown('<div class="left-sidebar">', unsafe_allow_html=True)

    # --- Selector de País ---
    st.markdown('<p class="sidebar-title">🔍 Configuración</p>', unsafe_allow_html=True)
    st.markdown('<span class="selector-hint">👉 Haz click aquí para cambiar país</span>', unsafe_allow_html=True)
    default_idx = all_countries.index("Colombia") if "Colombia" in all_countries else 0
    selected_country = st.selectbox("País", options=all_countries, index=default_idx, label_visibility="collapsed")

    # Bandera del país
    country_rows = df[df["Country"] == selected_country]
    if not country_rows.empty and "Country Code" in country_rows.columns:
        iso3 = country_rows["Country Code"].values[0]
        iso2 = ISO3_TO_ISO2.get(iso3, "")
    else:
        iso2 = ""

    flag_html = f'<img src="https://flagcdn.com/w80/{iso2}.png" width="64" style="border-radius:4px; box-shadow:0 2px 6px rgba(0,0,0,0.12);">' if iso2 else "🏳"
    st.markdown(f"""
    <div style="text-align:center; padding:14px; background:#F8FAFD; border:1px solid #E2E8F0; border-radius:12px; margin-bottom:6px;">
        {flag_html}
        <div style="font-size:0.9rem; font-weight:700; color:#1E293B; margin-top:8px;">{selected_country}</div>
    </div>
    """, unsafe_allow_html=True)

    selected_region = get_region(selected_country)
    if selected_region:
        st.markdown(f'<div class="region-badge">🌎 Región: {selected_region}</div>', unsafe_allow_html=True)

    st.markdown("---")

    # --- Mapa Regional ---
    region_countries = REGION_MAP.get(selected_region, []) if selected_region else []
    if region_countries:
        st.markdown(f'<p class="sidebar-title">🗺️ {selected_region}</p>', unsafe_allow_html=True)
        map_df = df.loc[(df["Country"].isin(region_countries)) & (df["Year"] == latest_year)].copy()
        if not map_df.empty:
            fig_map = px.choropleth(
                map_df,
                locations="Country Code",
                color="pct",
                color_continuous_scale="Blues",
                hover_name="Country",
                hover_data={"pct": ":.1f", "Country Code": False}
            )
            fig_map.update_geos(
                showframe=False, showcoastlines=True, coastlinecolor="#CBD5E1",
                showcountries=True, countrycolor="white",
                bgcolor="rgba(0,0,0,0)"
            )
            fig_map.update_layout(
                margin=dict(l=0, r=0, t=0, b=0),
                height=160,
                coloraxis_showscale=False,
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_map, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")

    # --- Conceptos Clave ---
    st.markdown('<p class="sidebar-title">📌 Conceptos Clave</p>', unsafe_allow_html=True)
    st.markdown("""
    <div class="concept-card">
        <div class="concept-icon">🏛️</div>
        <b>Representación Parlamentaria:</b>
        <p>Porcentaje de escaños ocupados por mujeres en los parlamentos nacionales.</p>
        <div class="meta-ideal">🎯 Meta Ideal: 50% (Paridad).</div>
    </div>
    <div class="concept-card">
        <div class="concept-icon">📊</div>
        <b>Paridad 2030:</b>
        <p>Objetivo ONU para alcanzar una representación femenina del 50% a nivel legislativo.</p>
    </div>
    <div class="concept-card">
        <div class="concept-icon">📏</div>
        <b>Gap to Parity:</b>
        <p>Diferencia entre el % actual y el objetivo del 50%. Un valor negativo indica rezago.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =============================================
# CONTENIDO PRINCIPAL
# =============================================
with col_main:

    # --- Datos del país seleccionado ---
    c_df = df[df["Country"] == selected_country].sort_values("Year")
    c_latest  = c_df["pct"].iloc[-1] if not c_df.empty else 0
    c_2015    = c_df.loc[c_df["Year"] == 2015, "pct"].iloc[0] if not c_df.loc[c_df["Year"] == 2015].empty else c_latest

    # --- Promedio Regional ---
    if region_countries:
        regional_avg = df.loc[(df["Country"].isin(region_countries)) & (df["Year"] == latest_year), "pct"].mean()
        region_trend_df = df[df["Country"].isin(region_countries)].groupby("Year")["pct"].mean().reset_index()
    else:
        regional_avg = global_latest
        region_trend_df = pd.DataFrame()

    # --- Predicción de paridad del PAÍS ---
    if len(c_df) >= 3:
        X_c = c_df["Year"].values.reshape(-1, 1)
        y_c = c_df["pct"].values
        lin_c = LinearRegression().fit(X_c, y_c)
        slope_c = lin_c.coef_[0]
        if slope_c > 0.05:
            pred_year_c = int((50 - lin_c.intercept_) / slope_c)
            if pred_year_c > latest_year:
                parity_display = str(pred_year_c)
                parity_color   = "purple"
            else:
                parity_display = "Ya lograda"
                parity_color   = "green"
            parity_trend = "<span class='up'>↗ Tendencia ascendente</span>"
        else:
            parity_display = "En riesgo"
            parity_color   = "coral"
            parity_trend   = "<span class='down'>↘ Perdiendo representación</span>"
    else:
        parity_display = "N/D"
        parity_color   = "blue"
        parity_trend   = ""

    # --- Diferencias vs benchmarks ---
    diff_vs_global = c_latest - global_latest
    diff_vs_region = c_latest - regional_avg
    gap_parity     = 50.0 - c_latest

    dg_arrow = "↑" if diff_vs_global >= 0 else "↓"
    dg_cls   = "up" if diff_vs_global >= 0 else "down"
    dr_arrow = "↑" if diff_vs_region >= 0 else "↓"
    dr_cls   = "up" if diff_vs_region >= 0 else "down"
    dc_arrow = "↗" if c_latest > c_2015 else "↘"
    dc_cls   = "up" if c_latest > c_2015 else "down"

    # ========== KPI CARDS ==========
    st.markdown(f"""
    <div class="kpi-row">
        <div class="kpi-card {parity_color}">
            <div class="kpi-label">🎯 Paridad ({selected_country})</div>
            <div class="kpi-value {parity_color}">{parity_display}</div>
            <div class="kpi-trend">{parity_trend}</div>
        </div>
        <div class="kpi-card blue">
            <div class="kpi-label">🏳 {selected_country}</div>
            <div class="kpi-value blue">{c_latest:.1f}%</div>
            <div class="kpi-trend"><span class="{dc_cls}">{dc_arrow} {abs(c_latest-c_2015):.1f} pts desde 2015</span></div>
        </div>
        <div class="kpi-card green">
            <div class="kpi-label">🌐 Promedio Global</div>
            <div class="kpi-value green">{global_latest:.1f}%</div>
            <div class="kpi-trend"><span class="{dg_cls}">{dg_arrow} {abs(diff_vs_global):.1f} pts vs Global</span></div>
        </div>
        <div class="kpi-card coral">
            <div class="kpi-label">⚠️ Brecha a Paridad (País)</div>
            <div class="kpi-value coral">−{gap_parity:.1f} pts</div>
            <div class="kpi-trend"><span class="{dr_cls}">{dr_arrow} {abs(diff_vs_region):.1f} pts vs Región</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ========== GRÁFICOS ==========
    col_l, col_r = st.columns([6, 4], gap="medium")

    # --- Línea de Tendencia ---
    with col_l:
        st.markdown(f"""
        <div class="chart-card">
            <div class="chart-title">Evolución de la Representación Femenina (1997–{latest_year})</div>
            <div class="chart-subtitle">{selected_country} &nbsp;·&nbsp; Global &nbsp;·&nbsp; {selected_region or "Mundo"}</div>
        </div>
        """, unsafe_allow_html=True)

        fig_line = go.Figure()

        # Global (gris punteado)
        fig_line.add_trace(go.Scatter(
            x=world_df["Year"], y=world_df["pct"],
            mode="lines", name="Promedio Global",
            line=dict(color="#CBD5E1", width=2, dash="dot"),
        ))

        # Regional (verde suave)
        if not region_trend_df.empty:
            fig_line.add_trace(go.Scatter(
                x=region_trend_df["Year"], y=region_trend_df["pct"],
                mode="lines", name=selected_region,
                line=dict(color="#34D399", width=2.5),
            ))

        # País seleccionado (azul vibrante)
        fig_line.add_trace(go.Scatter(
            x=c_df["Year"], y=c_df["pct"],
            mode="lines+markers", name=selected_country,
            line=dict(color="#3B82F6", width=3.5),
            marker=dict(size=5, color="#3B82F6"),
        ))

        # Línea de Paridad 50%
        fig_line.add_hline(
            y=50, line_dash="dash", line_color="#EF4444", line_width=1.5,
            annotation_text="🎯 Paridad 50%",
            annotation_position="top right",
            annotation_font=dict(size=10, color="#EF4444")
        )

        fig_line.update_layout(
            plot_bgcolor="white", paper_bgcolor="white",
            showlegend=True,
            legend=dict(orientation="h", y=1.12, x=0, font=dict(size=10, color="#64748B"), bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=5, r=15, t=10, b=5),
            height=320,
            xaxis=dict(showgrid=False, zeroline=False, linecolor="#E2E8F0", tickfont=dict(size=10, color="#94A3B8")),
            yaxis=dict(
                showgrid=True, gridcolor="#F1F5F9", zeroline=False,
                tickformat=".0f", ticksuffix="%",
                tickfont=dict(size=10, color="#94A3B8"), range=[0, 70]
            ),
        )
        st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

    # --- Barras por Región ---
    with col_r:
        region_label = selected_region or "Global"
        st.markdown(f"""
        <div class="chart-card">
            <div class="chart-title">Representación por Región ({latest_year})</div>
            <div class="chart-subtitle">vs. Promedio Global {global_latest:.1f}% · País destacado en azul</div>
        </div>
        """, unsafe_allow_html=True)

        # Calcular promedio por región
        region_avgs = {}
        for reg, ctries in REGION_MAP.items():
            vals = df.loc[(df["Country"].isin(ctries)) & (df["Year"] == latest_year), "pct"]
            region_avgs[reg] = vals.mean() if len(vals) > 0 else 0.0

        sorted_regs = sorted(region_avgs.items(), key=lambda x: x[1])
        r_names  = [r[0] for r in sorted_regs]
        r_vals   = [r[1] for r in sorted_regs]
        bar_clrs = ["#3B82F6" if r == selected_region else "#93C5FD" for r in r_names]

        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            y=r_names, x=r_vals,
            orientation="h",
            marker=dict(color=bar_clrs),
            text=[f"{v:.1f}%" for v in r_vals],
            textposition="outside",
            textfont=dict(size=10, color="#64748B"),
        ))

        # Diamante rojo marcando el país dentro de su región
        if selected_region in region_avgs and c_latest:
            fig_bar.add_trace(go.Scatter(
                x=[c_latest], y=[selected_region],
                mode="markers+text",
                marker=dict(color="#EF4444", size=12, symbol="diamond"),
                text=[f"  {selected_country}"],
                textposition="middle right",
                textfont=dict(size=9, color="#EF4444"),
                showlegend=False
            ))

        # Línea global de referencia
        fig_bar.add_vline(
            x=global_latest, line_dash="dot", line_color="#94A3B8", line_width=1.5,
            annotation_text=f"Global {global_latest:.1f}%",
            annotation_position="top right",
            annotation_font=dict(size=9, color="#94A3B8")
        )

        fig_bar.update_layout(
            plot_bgcolor="white", paper_bgcolor="white",
            showlegend=False,
            margin=dict(l=5, r=90, t=10, b=5),
            height=320,
            xaxis=dict(
                showgrid=True, gridcolor="#F1F5F9", zeroline=False,
                tickformat=".0f", ticksuffix="%",
                tickfont=dict(size=9, color="#94A3B8"), range=[0, 55]
            ),
            yaxis=dict(showgrid=False, zeroline=False, tickfont=dict(size=10, color="#334155")),
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

    # ========== INSIGHT DINÁMICO ==========
    vs_global_word = "supera" if diff_vs_global >= 0 else "está por debajo de"
    vs_region_word = "lidera" if diff_vs_region >= 0 else "está rezagado frente a"
    gap_color      = "#EF4444" if gap_parity > 15 else "#D97706" if gap_parity > 5 else "#059669"

    if slope_c > 0.05 if len(c_df) >= 3 else False:
        accion_extra = f"Al ritmo actual, <b>{selected_country}</b> alcanzaría la paridad en <b style='color:#7C3AED;'>~{parity_display}</b>. Los países que han acelerado este indicador comparten una característica: reformas estructurales (cuotas de género, financiación diferenciada de campañas)."
    else:
        accion_extra = f"<span style='color:#EF4444;'>⚠️ <b>Alerta:</b> La tendencia actual es negativa</span> — {selected_country} está <b>perdiendo representación</b> femenina. Es crítico revisar y activar políticas de inclusión para revertir esta tendencia."

    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">💡 Insight Clave · {selected_country.upper()}</div>
        <div class="insight-body">
            <b>HALLAZGO:</b> En {latest_year}, <b>{selected_country}</b> registra una representación parlamentaria femenina del
            <b>{c_latest:.1f}%</b>. Esto {vs_global_word} el promedio global (<b>{global_latest:.1f}%</b>)
            en <b>{abs(diff_vs_global):.1f} pts</b>, y {vs_region_word} su región —{selected_region or "sin región"}— (<b>{regional_avg:.1f}%</b>)
            en <b>{abs(diff_vs_region):.1f} pts</b>. La brecha hacia la paridad total es de
            <b style="color:{gap_color};">{gap_parity:.1f} puntos porcentuales</b>.
            <br><br>
            <b>ACCIÓN:</b> {accion_extra} Este análisis puede usarse para priorizar benchmarks regionales
            y diseñar estrategias de largo plazo orientadas a resultados medibles.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- FOOTER ---
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 20px; color: #94A3B8; font-size: 0.85rem; line-height: 1.6;">
        © 2026 Fayder Arroyo — Data & BI · Innovación Tecnológica<br>
        <span style="font-style: italic;">Desarrollado con pasión por la analítica y la tecnología.</span>
    </div>
    """, unsafe_allow_html=True)
