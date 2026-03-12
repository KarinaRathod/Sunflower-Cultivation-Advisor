import streamlit as st
import pandas as pd
import plotly.express as px
import io

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SunAdvisor Pro",
    page_icon="🌻",
    layout="wide"
)

# ---------------- CUSTOM STYLING ----------------
st.markdown("""
    <style>
    .main { background-color: #fcfaf2; }
    [data-testid="stMetricValue"] { font-size: 1.8rem; color: #d4a017; }
    .stDataFrame { border: 1px solid #ffcc00; border-radius: 5px; }
    </style>
    """, unsafe_allow_html=True)

# ---------------- DATA LOADING & CLEANING ----------------
@st.cache_data
def load_and_clean_data():
    csv_data = """Variety,Growing_Season,Optimal_Temperature_C,Soil_Type,pH_Range,Rainfall_mm,Irrigation_Frequency_Days,Days_to_Maturity,Expected_Yield_kg_per_ha,Plant_Height_cm,Head_Diameter_cm,Oil_Content_Percent,Protein_Content_Percent,Phosphorus_kg_per_ha,Nitrogen_kg_per_ha,Potassium_kg_per_ha,Disease_Risk,Pest_Risk,Weed_Control_Method,Sowing_Depth_cm,Plant_Spacing_cm,Row_Spacing_cm,Germination_Rate_Percent,Water_Requirement_mm,Harvesting_Readiness_Grain_Moisture_Percent,Market_Value_USD_per_ton,Region,Production_Cost_USD_per_ha
Hysun-33,Kharif,25-30,Loamy Soil,6.0-7.5,600-800,10-12,105,3500-4500,150-180,15-18,42-45,18-20,50-75,100-120,40-60,Low,Medium,Herbicide + Manual,2-3,20-25,60-70,85,450-550,12-14,280-320,Punjab,400-500
Hysun-38,Rabi,22-28,Sandy Loam,6.5-7.8,500-700,8-10,100,3200-4200,140-170,14-17,43-46,19-21,60-80,90-110,50-70,Medium,Medium,Herbicide + Manual,2-3,22-28,65-75,80,400-500,12-14,290-330,Sindh,420-520
Sunflower-268,Kharif,24-29,Clay Loam,6.0-7.5,650-850,9-11,108,3800-4800,160-190,16-20,41-44,17-19,55-70,110-130,45-65,Low,Low,Mechanical,2-3,20-24,60-70,90,500-600,12-14,275-315,Punjab,380-480
Hysun-41,Kharif,25-31,Loamy Soil,6.2-7.6,700-900,10-13,110,4000-5000,170-200,17-21,44-47,20-22,70-90,120-140,55-75,Medium,Medium,Herbicide + Manual,2-3,20-26,65-75,88,550-650,12-14,300-340,Sindh,450-550
Sunflower-256,Rabi,21-27,Sandy Loam,6.5-7.8,450-650,7-9,98,2800-3800,130-160,13-16,40-43,16-18,45-60,80-100,40-55,Low,Low,Manual,2-3,24-30,70-80,92,350-450,12-14,260-300,Khyber Pakhtunkhwa,350-450
Hysun-51,Kharif,26-32,Loamy Soil,6.0-7.5,750-950,11-14,112,4200-5200,180-210,18-22,45-48,21-23,80-100,130-150,60-80,Medium,High,Integrated,2-3,18-22,60-70,87,600-700,12-14,310-350,Punjab,500-600
Sunflower-9423,Rabi,22-28,Clay Loam,6.0-7.5,500-700,8-10,102,3100-4100,145-175,15-18,42-45,18-20,55-75,95-115,50-70,Low,Medium,Herbicide,2-3,22-28,65-75,85,420-520,12-14,270-310,Balochistan,380-480
Hysun-33,Kharif,25-30,Loamy Soil,6.0-7.5,600-800,10-12,106,3600-4600,155-185,16-19,42-45,18-20,55-80,105-125,45-65,Low,Medium,Manual,2-3,20-25,60-70,84,470-570,12-14,285-325,Punjab,410-510
NK6640HO,Kharif,24-29,Sandy Loam,6.5-7.5,650-800,9-11,104,3700-4700,160-190,15-19,43-46,19-21,60-80,100-120,55-75,Medium,Low,Herbicide,2-3,20-24,60-70,86,480-580,12-14,295-335,Sindh,430-530
PSH-161,Rabi,21-27,Loamy Soil,6.2-7.8,480-680,8-10,99,2900-3900,135-165,14-17,41-44,17-19,50-65,85-105,45-60,Low,Medium,Manual,2-3,23-29,70-80,89,380-480,12-14,265-305,Khyber Pakhtunkhwa,360-460
Hysun-38,Kharif,25-31,Clay Loam,6.0-7.5,700-900,10-12,107,3900-4900,165-195,17-20,43-46,19-21,65-85,115-135,55-75,Medium,Medium,Integrated,2-3,20-26,65-75,87,520-620,12-14,300-340,Punjab,450-550
Sunflower-268,Rabi,22-28,Sandy Loam,6.5-7.8,550-750,8-10,101,3200-4200,145-175,15-18,41-44,17-19,55-70,95-115,50-70,Low,Low,Herbicide,2-3,22-28,65-75,86,450-550,12-14,270-310,Sindh,400-500
Hysun-41,Rabi,21-27,Loamy Soil,6.2-7.6,480-680,7-9,100,3000-4000,140-170,14-17,43-46,18-20,50-70,90-110,45-60,Low,Medium,Manual,2-3,24-30,70-80,88,390-490,12-14,275-315,Balochistan,370-470
NK6640HO,Rabi,22-28,Clay Loam,6.0-7.5,520-720,9-11,103,3300-4300,150-180,15-18,42-45,18-20,60-75,100-120,50-70,Medium,Low,Herbicide,2-3,22-28,65-75,85,460-560,12-14,285-325,Punjab,420-520
PSH-161,Kharif,26-31,Loamy Soil,6.2-7.8,750-950,10-13,109,4100-5100,175-205,17-21,44-47,20-22,75-95,125-145,60-80,Medium,High,Integrated,2-3,20-26,65-75,86,560-660,12-14,305-345,Sindh,480-580
Sunflower-9423,Kharif,25-30,Sandy Loam,6.5-7.5,680-880,9-11,105,3800-4800,160-190,16-19,43-46,19-21,65-85,110-130,55-75,Low,Medium,Herbicide,2-3,20-24,60-70,87,510-610,12-14,295-335,Khyber Pakhtunkhwa,440-540
Hysun-51,Rabi,21-27,Loamy Soil,6.0-7.5,450-650,7-9,98,2700-3700,130-160,13-16,44-47,19-21,45-60,80-100,40-55,Low,Medium,Manual,2-3,24-30,70-80,90,360-460,12-14,280-320,Punjab,350-450
Hysun-33,Rabi,22-28,Clay Loam,6.0-7.5,520-720,8-10,102,3100-4100,145-175,14-17,42-45,17-19,50-65,95-115,45-60,Low,Low,Herbicide,2-3,22-28,65-75,88,420-520,12-14,270-310,Sindh,380-480
PSH-161,Rabi,21-27,Sandy Loam,6.5-7.8,480-680,8-10,100,2800-3800,135-165,13-16,41-44,16-18,50-65,80-100,40-55,Low,Medium,Manual,2-3,23-29,70-80,89,380-480,12-14,255-295,Balochistan,340-440"""
    
    df = pd.read_csv(io.StringIO(csv_data))

    def parse_range(val):
        if isinstance(val, str) and '-' in val:
            try:
                parts = val.split('-')
                return (float(parts[0]) + float(parts[1])) / 2
            except:
                return 0
        return pd.to_numeric(val, errors='coerce')

    numeric_cols = [
        "Expected_Yield_kg_per_ha", "Oil_Content_Percent", 
        "Nitrogen_kg_per_ha", "Phosphorus_kg_per_ha", "Potassium_kg_per_ha",
        "Market_Value_USD_per_ton", "Production_Cost_USD_per_ha"
    ]
    
    for col in numeric_cols:
        df[col + "_avg"] = df[col].apply(parse_range)
    
    return df

df = load_and_clean_data()

# ---------------- SIDEBAR ----------------
st.sidebar.header("🚜 Planning Tools")

# Removed Region, kept Season
season = st.sidebar.selectbox("Growing Season", ["All"] + sorted(df["Growing_Season"].unique().tolist()))

st.sidebar.divider()

# NEW FEATURE: ROI Calculator
st.sidebar.subheader("💰 Profit Estimator")
land_size = st.sidebar.number_input("Farm Size (Hectares)", min_value=0.1, value=1.0, step=0.5)

# Filtering Data
filtered_df = df.copy()
if season != "All": filtered_df = filtered_df[filtered_df["Growing_Season"] == season]

# ---------------- HEADER ----------------
st.title("🌻 SunAdvisor Pro")
st.markdown("### Decision Support System for Optimized Sunflower Production")

# ---------------- TABS ----------------
tab1, tab2, tab3 = st.tabs(["📊 Market & Yield", "📋 Variety Guide", "💵 Economics & ROI"])

with tab1:
    m1, m2, m3 = st.columns(3)
    m1.metric("Varieties Available", len(filtered_df))
    m2.metric("Avg Yield Potential", f"{filtered_df['Expected_Yield_kg_per_ha_avg'].mean():.0f} kg/ha")
    m3.metric("Avg Oil %", f"{filtered_df['Oil_Content_Percent_avg'].mean():.1f}%")

    st.subheader("Variety Comparison")
    fig1 = px.scatter(
        filtered_df, x="Oil_Content_Percent_avg", y="Expected_Yield_kg_per_ha_avg", 
        size="Nitrogen_kg_per_ha_avg", color="Variety",
        title="Yield vs Oil Content (Bubble Size = Nitrogen Requirement)",
        labels={'Expected_Yield_kg_per_ha_avg': 'Yield (kg/ha)', 'Oil_Content_Percent_avg': 'Oil %'},
        template="plotly_white"
    )
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    st.subheader("Field Specifications")
    target_variety = st.selectbox("Detailed Guide for:", df["Variety"].unique())
    v_data = df[df["Variety"] == target_variety].iloc[0]

    c1, c2, c3 = st.columns(3)
    c1.metric("Maturity", f"{v_data['Days_to_Maturity']} Days")
    c2.metric("Sowing Depth", f"{v_data['Sowing_Depth_cm']} cm")
    c3.metric("Germination Rate", f"{v_data['Germination_Rate_Percent']}%")

    st.write("---")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**🌱 Soil & Environment**")
        st.write(f"Type: {v_data['Soil_Type']} (pH: {v_data['pH_Range']})")
        st.write(f"Spacing: {v_data['Plant_Spacing_cm']}cm (Plant) / {v_data['Row_Spacing_cm']}cm (Row)")
    with col_b:
        st.markdown("**🧪 Nutrients (kg/ha)**")
        st.write(f"Nitrogen: {v_data['Nitrogen_kg_per_ha']}")
        st.write(f"Phosphorus: {v_data['Phosphorus_kg_per_ha']}")
        st.write(f"Potassium: {v_data['Potassium_kg_per_ha']}")

with tab3:
    st.subheader("Financial ROI Analysis")
    st.write(f"Analysis based on **{land_size} Hectare(s)** of land.")
    
    # Calculation Logic
    calc_df = filtered_df.copy()
    calc_df['Total_Cost'] = calc_df['Production_Cost_USD_per_ha_avg'] * land_size
    calc_df['Total_Revenue'] = (calc_df['Expected_Yield_kg_per_ha_avg'] / 1000) * calc_df['Market_Value_USD_per_ton_avg'] * land_size
    calc_df['Estimated_Profit'] = calc_df['Total_Revenue'] - calc_df['Total_Cost']
    
    # Display Profit Chart
    fig_profit = px.bar(
        calc_df, x="Variety", y="Estimated_Profit",
        color="Estimated_Profit", 
        title=f"Estimated Net Profit for {land_size} Ha",
        labels={'Estimated_Profit': 'Profit (USD)'},
        color_continuous_scale="RdYlGn"
    )
    st.plotly_chart(fig_profit, use_container_width=True)
    
    st.markdown("#### Economic Breakdown Table")
    breakdown = calc_df[['Variety', 'Total_Cost', 'Total_Revenue', 'Estimated_Profit']]
    st.dataframe(breakdown.style.format(precision=2).background_gradient(subset=['Estimated_Profit'], cmap='RdYlGn'), use_container_width=True)

# ---------------- FOOTER ----------------
st.divider()
st.caption("SunAdvisor v2.1 • Data derived from regional cultivation benchmarks ")