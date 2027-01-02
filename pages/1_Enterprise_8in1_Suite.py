import streamlit as st
from src.ui_theme import inject_app_css, render_brand_footer


st.set_page_config(
    page_title="AeroGuard & TerraScope | 8-in-1 Enterprise Suite",
    page_icon="🏢",
    layout="wide"
)
inject_app_css()

st.sidebar.image("assets/aero logo.png", use_container_width=True)
st.sidebar.page_link(
    "app.py",
    label="← Back to Live AQI Console",
    icon="🌬️",
    use_container_width=True,
)
st.sidebar.divider()
st.sidebar.caption("Built by **Appala Srinivas Tanakala**\n\nTanakala AI Solutions • Visakhapatnam")

# Top Back Link in Main Area (visible even when sidebar is collapsed)
st.page_link(
    "app.py",
    label="← Back to Live AQI Console",
    icon="🌬️",
)

st.title("🏢 AeroGuard & TerraScope — 8-in-1 Enterprise Suite")
st.subheader("Automated Daily Compliance PDFs & Multi-Domain Geospatial Intelligence")

st.info(
    "Built for factories, construction sites, infrastructure planners, and environmental consultants. "
    "Receive scheduled **8:00 AM IST** compliance certificates and multi-site dossiers across 8 satellite-backed domains."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🛰️ 8-in-1 Geospatial & Subsurface Modules")
    st.markdown("""
    1. **Air Quality & Urban Stagnation:** 5-point Copernicus CAMS interpolation, CPCB AQI physics & 1.5 km OSM industrial downscaling.
    2. **Groundwater & Borewell Feasibility:** Subsurface hydrogeological screening and aquifer potential analysis.
    3. **Solar Rooftop Potential:** Irradiance modeling and photovoltaic yield estimation via **NASA POWER**.
    4. **Flood & Terrain Risk:** High-resolution **90m Digital Elevation Model (DEM)** hydrological risk mapping.
    5. **Cyclone Wind & Barometric Pressure Watch:** Real-time storm tracking and severe weather alerts via **NOAA GFS**.
    6. **Agriculture & Micro-Climate Advisory:** Soil moisture, evapotranspiration & crop telemetry via **ERA5-Land**.
    7. **Minerals, Oil & Sedimentary Basin Screening:** Global stratigraphic profiling powered by **Macrostrat**.
    8. **Carbon & Sustainability Control Center:** Site-level emissions screening and ESG reporting metrics.
    """)

with col2:
    st.markdown("### ⚡ Enterprise Automation & Delivery")
    st.markdown("""
    * **Scheduled 8:00 AM IST Daily Reports:** Automated TLS SMTP email delivery of stamped compliance PDFs for active industrial and construction sites.
    * **All-in-One 8-Domain Master Site Dossiers:** Comprehensive, stitched-map FPDF2 certificates covering all 8 domains for any coordinate worldwide.
    * **Multi-Site Batch Monitoring & ZIP Export:** Audit dozens of project coordinates simultaneously with one-click ZIP packaging.
    * **URL Query Mode Locking (`?mode=...`):** Deploy dedicated single-domain portals or client views from one unified engine.
    * **Strict Marine & Boundary Validation:** Automated offshore/territorial-water validation via OpenStreetMap Nominatim & BigDataCloud.
    """)

st.divider()

st.markdown("### 📩 Request AeroGuard Enterprise Access")
st.write(
    "Submit the Enterprise Access Form or connect directly with **Appala Srinivas Tanakala (Tanakala AI Solutions)** "
    "to schedule a live walkthrough, request custom site onboarding, or inquire about enterprise licensing:"
)

btn1, btn2, btn3, btn4 = st.columns(4)
with btn1:
    st.link_button(
        "📝 Enterprise Access Form",
        "https://forms.gle/WoRj89wKQfdAgi7WA",
        type="primary",
        use_container_width=True
    )
with btn2:
    st.link_button(
        "✉️ Email Enterprise Inquiry",
        "mailto:tasrinivass@gmail.com",
        use_container_width=True
    )
with btn3:
    st.link_button(
        "💼 Connect on LinkedIn",
        "https://www.linkedin.com/in/srinivas-t-a-557637119/",
        use_container_width=True
    )
with btn4:
    st.link_button(
        "🌐 Explore AI Portfolio",
        "https://srinivasta.github.io",
        use_container_width=True
    )

render_brand_footer()

