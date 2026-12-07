import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Minimalist D2C Audit & Insights Dashboard",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Minimalist Clinical Aesthetic
st.markdown("""
<style>
    .main { background-color: #F8F9FA; }
    .stMetric { background-color: #FFFFFF; padding: 15px; border-radius: 8px; border: 1px solid #E9ECEF; }
    h1, h2, h3 { color: #1F4E78; font-family: 'Helvetica Neue', sans-serif; }
    .stAlert { border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

# --- NAVIGATION SIDEBAR ---
st.sidebar.title("🧪 Minimalist Analytics")
st.sidebar.markdown("**NLP & Strategic Market Research Dashboard**")
menu = st.sidebar.radio(
    "Navigate Views:",
    [
        "1. Executive Summary & KPIs",
        "2. Sentiment Heatmaps & Matrix",
        "3. User Personas & Drivers",
        "4. Routine Layering & Purging Tool",
        "5. Operational Roadmap"
    ]
)

# --- DATASETS ---
@st.cache_data
def load_sentiment_data():
    return pd.DataFrame([
        {"Category": "Niacinamide 10% Serum", "Efficacy": 0.96, "Elegance": 0.88, "Packaging": 0.30, "Price_Value": 0.92, "Net_Index": 0.77, "Tone": "Delighted & Relieved", "Friction": "Standard Glass Dropper"},
        {"Category": "Salicylic Acid Cleanser", "Efficacy": 0.85, "Elegance": 0.45, "Packaging": 0.35, "Price_Value": 0.88, "Net_Index": 0.63, "Tone": "Cautiously Hopeful", "Friction": "Purging Anxieties (Weeks 1-2)"},
        {"Category": "SPF 50 Sunscreen", "Efficacy": 0.40, "Elegance": -0.85, "Packaging": 0.75, "Price_Value": 0.50, "Net_Index": 0.20, "Tone": "Frustrated & Disappointed", "Friction": "White Cast & Heavy Pilling"},
        {"Category": "Maleic Hair Serum", "Efficacy": 0.98, "Elegance": 0.95, "Packaging": 0.90, "Price_Value": 0.85, "Net_Index": 0.92, "Tone": "Thrilled & Enthusiastic", "Friction": "None (High Advocacy)"},
        {"Category": "Vitamin C 10% Serum", "Efficacy": 0.90, "Elegance": 0.50, "Packaging": -0.80, "Price_Value": 0.70, "Net_Index": 0.33, "Tone": "Annoyed & Skeptical", "Friction": "Rapid Oxidation & Cap Leaks"},
        {"Category": "5% Marula Moisturizer", "Efficacy": 0.91, "Elegance": 0.89, "Packaging": 0.85, "Price_Value": 0.95, "Net_Index": 0.90, "Tone": "Satisfied & Trusting", "Friction": "None"},
        {"Category": "Website UI & Nav", "Efficacy": 0.70, "Elegance": 0.60, "Packaging": 0.82, "Price_Value": 0.75, "Net_Index": 0.72, "Tone": "Confident & Efficient", "Friction": "Mobile Page Speed"},
        {"Category": "Checkout Flow", "Efficacy": 0.85, "Elegance": 0.80, "Packaging": 0.88, "Price_Value": 0.80, "Net_Index": 0.83, "Tone": "Pleased & Reassured", "Friction": "Promo Code Glitches"}
    ])

@st.cache_data
def load_persona_data():
    return pd.DataFrame([
        {"Persona": "Aanya (Clinical Skinsider)", "Transparency": 0.95, "Layerability": -0.40, "Reliability": -0.65, "Value": 0.80, "Safety": 0.85, "Overall": 0.31, "Focus": "Active Concentration & Clinical Proof"},
        {"Persona": "Rohan (Budget Student)", "Transparency": 0.75, "Layerability": 0.10, "Reliability": 0.20, "Value": 0.98, "Safety": 0.60, "Overall": 0.53, "Focus": "Price-to-Performance Ratio"},
        {"Persona": "Priya (Sensitive Barrier)", "Transparency": 0.88, "Layerability": -0.20, "Reliability": -0.30, "Value": 0.70, "Safety": 0.95, "Overall": 0.41, "Focus": "Fragrance-Free Barrier Repair"},
        {"Persona": "Kavya (Haircare Enthusiast)", "Transparency": 0.90, "Layerability": 0.85, "Reliability": 0.80, "Value": 0.85, "Safety": 0.88, "Overall": 0.86, "Focus": "Salon-Grade Damage Repair"}
    ])

df_sentiment = load_sentiment_data()
df_personas = load_persona_data()

# --- VIEW 1: EXECUTIVE SUMMARY ---
if menu == "1. Executive Summary & KPIs":
    st.title("🧪 Minimalist D2C Audit & Insights")
    st.caption("Updated NLP Sentiment & Market Research Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Net Sentiment Score", "+50.1", "High Brand Equity")
    col2.metric("Positive Sentiment", "66.7%", "Active Efficacy")
    col3.metric("Neutral / Purging", "16.7%", "Adjustment Phase")
    col4.metric("Negative Friction", "16.6%", "Packaging & Pilling")
    
    st.divider()
    
    st.subheader("📌 Key Strategic Insights")
    st.markdown("""
    * **Primary Delight Driver**: Clinical active transparency (% concentrations listed front-of-pack) and rapid barrier repair.
    * **Core Friction Points**: 
        1. **Sunscreen Pilling**: SPF 50 layers poorly under makeup and leaves white cast on Fitzpatrick skin types IV-VI.
        2. **Vitamin C Oxidation**: Glass dropper packaging causes rapid formula degradation and leakage.
        3. **Purging Anxiety**: Customers mistake early BHA/Salicylic Acid purging for bad reactions without onboarding guidance.
    """)

# --- VIEW 2: SENTIMENT HEATMAPS & MATRIX ---
elif menu == "2. Sentiment Heatmaps & Matrix":
    st.title("🔥 Interactive Sentiment Heatmaps & Matrix")
    
    tab1, tab2 = st.tabs(["Interactive Heatmap Chart", "Data Matrix Table"])
    
    with tab1:
        st.subheader("Product & Website Experience Sentiment Heatmap")
        heatmap_df = df_sentiment.set_index("Category")[["Efficacy", "Elegance", "Packaging", "Price_Value"]]
        
        fig = px.imshow(
            heatmap_df,
            labels=dict(x="Dimension", y="Product / Touchpoint", color="Sentiment Index"),
            x=["Efficacy Score", "Cosmetic Elegance", "Packaging / UX", "Price / Value"],
            y=heatmap_df.index,
            color_continuous_scale="RdYlGn",
            range_color=[-1, 1],
            text_auto=".2f",
            aspect="auto"
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.subheader("Complete Sentiment & Friction Matrix")
        st.dataframe(
            df_sentiment.style.background_gradient(subset=["Net_Index"], cmap="RdYlGn", vmin=-1, vmax=1),
            use_container_width=True
        )

# --- VIEW 3: USER PERSONAS ---
elif menu == "3. User Personas & Drivers":
    st.title("👤 Multi-User Persona Satisfaction Framework")
    
    persona_choice = st.selectbox("Select User Persona:", df_personas["Persona"].tolist())
    selected_p = df_personas[df_personas["Persona"] == persona_choice].iloc[0]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Profile Details")
        st.write(f"**Archetype Focus:** {selected_p['Focus']}")
        st.write(f"**Overall Satisfaction Index:** `{selected_p['Overall']:+.2f}`")
        
    with tab_col2 := col2:
        st.subheader("Driver Breakdown")
        radar_df = pd.DataFrame({
            "Driver": ["Transparency", "Layerability", "Packaging Reliability", "Value for Money", "Skin Safety"],
            "Score": [selected_p["Transparency"], selected_p["Layerability"], selected_p["Reliability"], selected_p["Value"], selected_p["Safety"]]
        })
        fig = px.bar(radar_df, x="Driver", y="Score", color="Score", color_continuous_scale="RdYlGn", range_y=[-1, 1])
        st.plotly_chart(fig, use_container_width=True)

# --- VIEW 4: ROUTINE CALCULATOR & PURGING TOOL ---
elif menu == "4. Routine Layering & Purging Tool":
    st.title("✨ Interactive Routine Layering & Purging Calculator")
    st.info("Strategic D2C Web Feature to Reduce Sunscreen Pilling & Purging Churn")
    
    st.subheader("1. Test Product Layering (Prevent Sunscreen Pilling)")
    serums = st.multiselect("Select Products in Your Routine:", ["Cleanser", "Vitamin C Serum", "Niacinamide Serum", "Moisturizer", "SPF 50 Sunscreen"], default=["Niacinamide Serum", "SPF 50 Sunscreen"])
    
    if "SPF 50 Sunscreen" in serums and len(serums) > 2:
        st.warning("⚠️ High Risk of Pilling Detected! Allow 2–3 minutes absorption time before applying sunscreen.")
    else:
        st.success("✅ Application order looks safe!")

    st.divider()
    
    st.subheader("2. Purging vs. Reaction Timeline")
    weeks = st.slider("Select Weeks of Active Cleanser/Exfoliant Use:", 1, 6, 2)
    if weeks <= 2:
        st.info("ℹ️ Week 1-2: Normal Skin Purging Phase. Tiny breakouts around chin/nose are expected as cell turnover accelerates.")
    else:
        st.success("🎉 Week 3+: Your skin barrier should be adapting! Smooth texture and cleared blemishes should emerge.")

# --- VIEW 5: OPERATIONAL ROADMAP ---
elif menu == "5. Operational Roadmap":
    st.title("🚀 Actionable Change Roadmap for Minimalist")
    
    st.markdown("""
    ### 1. Product Reformulation
    * **SPF 50 Sunscreen**: Transition to micro-dispersed UV filters with volatile alkane bases to eliminate pilling and white cast.
    
    ### 2. Packaging Engineering
    * **Vitamin C Serums**: Upgrade from glass droppers to opaque airless pump dispensers to prevent formula oxidation and spillage.
    
    ### 3. Digital UX & Post-Purchase Retention
    * **Purging Onboarding Workflows**: Implement automated post-purchase email/SMS sequences for BHA/Retinoid buyers explaining purging timeline.
    """)
