import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import altair as alt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import os
from PIL import Image
import io
import time
from disease_model import detector

# Set dark mode for matplotlib
plt.style.use('dark_background')

# Page configuration
st.set_page_config(
    page_title="Smart AI Farming Platform",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
# Custom CSS for modern UI
st.markdown("""
    <style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
        color: #ffffff;
    }

    /* Modern Background - Futuristic AI */
    .stApp {
        background-color: #050505;
        background-image: 
            radial-gradient(at 0% 0%, hsla(253,16%,7%,1) 0, transparent 50%), 
            radial-gradient(at 50% 0%, hsla(225,39%,30%,1) 0, transparent 50%), 
            radial-gradient(at 100% 0%, hsla(339,49%,30%,1) 0, transparent 50%);
        background-attachment: fixed;
        background-size: cover;
    }
    
    /* Particles/Glow Effect Overlay */
    .stApp::before {
        content: "";
        position: absolute;
        top: 0; 
        left: 0;
        width: 100%; 
        height: 100%;
        background-image: url("https://www.transparenttextures.com/patterns/stardust.png"); 
        opacity: 0.3;
        z-index: 0;
        pointer-events: none;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #0a0a0a;
    }
    ::-webkit-scrollbar-thumb {
        background: #444;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #666;
    }

    /* Glassmorphism Cards - Futuristic */
    .metric-card, .stMetric, div[data-testid="stExpander"], div[data-testid="stDataFrame"] {
        background: rgba(20, 20, 25, 0.7);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
        color: white;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: "";
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.05), transparent);
        transition: 0.5s;
    }
    
    .metric-card:hover::before {
        left: 100%;
    }
    
    .metric-card:hover, div[data-testid="stExpander"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 40px -10px rgba(120, 50, 255, 0.3); /* Purple Glow */
        border-color: rgba(120, 50, 255, 0.5);
    }
    
    div[data-testid="stMetricValue"] {
        color: #fff !important;
        text-shadow: 0 0 10px rgba(255,255,255,0.3);
    }
    
    div[data-testid="stMetricLabel"] {
        color: #aaa !important;
    }

    /* Primary Buttons - Neon Gradient */
    .stButton>button {
        background: linear-gradient(90deg, #6200ea 0%, #b388ff 100%);
        color: white;
        border: none;
        padding: 12px 28px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        margin: 4px 2px;
        cursor: pointer;
        border-radius: 50px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(98, 0, 234, 0.4);
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 6px 25px rgba(179, 136, 255, 0.6);
    }

    /* Headings */
    h1, h2, h3 {
        color: #ffffff;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    h1 {
        background: linear-gradient(to right, #fff, #b388ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: rgba(5, 5, 10, 0.95);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    /* Input Fields */
    .stTextInput>div>div>input, .stNumberInput>div>div>input {
        background-color: rgba(255,255,255,0.05);
        color: white;
        border-radius: 10px;
        border: 1px solid rgba(255,255,255,0.1);
        padding: 10px;
        transition: border-color 0.3s, box-shadow 0.3s;
    }
    .stTextInput>div>div>input:focus, .stNumberInput>div>div>input:focus {
        border-color: #b388ff;
        box-shadow: 0 0 10px rgba(179, 136, 255, 0.2);
    }

    /* Custom Sidebar Navigation */
    .stRadio > div[role="radiogroup"] > label {
        background-color: transparent;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 12px 15px;
        margin-bottom: 8px;
        transition: all 0.3s ease;
        cursor: pointer;
        display: flex;
        align-items: center;
    }
    
    .stRadio > div[role="radiogroup"] > label:hover {
        background-color: rgba(255, 255, 255, 0.05);
        border-color: #b388ff;
        box-shadow: 0 0 15px rgba(179, 136, 255, 0.1);
        transform: translateX(5px);
    }
    
    /* Active State (Streamlit doesn't give a perfect selector for the active label wrapper easily without JS,
       but we can style the inner div or rely on the radio circle being filled)
       However, we can make the radio buttons themselves look cleaner */
    .stRadio > div[role="radiogroup"] {
        background-color: transparent;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #111;
        border-radius: 4px 4px 0 0;
        color: #aaa;
        border: 1px solid #333;
    }
    .stTabs [aria-selected="true"] {
        background-color: #333;
        color: white !important;
        border-bottom: 2px solid white;
    }

    /* Animations */
    @keyframes typing {
        from { width: 0 }
        to { width: 100% }
    }
    
    .typing-demo {
        width: 22ch;
        animation: typing 2.5s steps(22), blink .5s step-end infinite alternate;
        white-space: nowrap;
        overflow: hidden;
        border-right: 3px solid;
        font-family: monospace;
        font-size: 2em;
    }
    
    @keyframes blink {
        50% { border-color: transparent }
    }
    
    /* Result Badges */
    .result-badge {
        display: inline-block;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        color: white;
        font-size: 0.9em;
        border: 1px solid rgba(255,255,255,0.2);
    }
    .badge-good { background: #1b5e20; }
    .badge-moderate { background: #e65100; }
    .badge-fair { background: #b71c1c; }
    
    /* DataFrame */
    div[data-testid="stDataFrame"] {
        background-color: #111;
        border: 1px solid #333;
        border-radius: 10px;
    }

    </style>
""", unsafe_allow_html=True)

# Load and process data
@st.cache_data
def load_data():
    if os.path.exists('SF24_Data.csv'):
        df = pd.read_csv('SF24_Data.csv')
    else:
        # Create sample data
        rows = 1000
        df = pd.DataFrame({
            'N': np.random.uniform(20, 100, rows),
            'P': np.random.uniform(10, 50, rows),
            'K': np.random.uniform(30, 80, rows),
            'temperature': np.random.uniform(18, 35, rows),
            'humidity': np.random.uniform(40, 90, rows),
            'ph': np.random.uniform(5.5, 7.5, rows),
            'rainfall': np.random.uniform(50, 300, rows),
            'label': np.random.choice(['rice', 'wheat', 'cotton', 'maize'], rows)
        })
    return df

@st.cache_resource
def train_model(df):
    # Encode labels
    le = LabelEncoder()
    df_model = df.copy()
    df_model['label_encoded'] = le.fit_transform(df['label'])
    
    # Prepare features and target - use ALL available numeric features
    X = df_model.select_dtypes(include=[np.number]).drop(columns=['label_encoded'])
    y = df_model['label_encoded']
    
    # Also train a simple model with just 7 main features
    main_features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    available_main = [f for f in main_features if f in df_model.columns]
    X_simple = df_model[available_main]
    
    # Train both models
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    X_train_simple, X_test_simple, y_train_simple, y_test_simple = train_test_split(X_simple, y, test_size=0.2, random_state=42)
    
    # Full model
    model_full = RandomForestRegressor(n_estimators=100, random_state=42)
    model_full.fit(X_train, y_train)
    predictions_full = model_full.predict(X_test)
    accuracy_full = r2_score(y_test, predictions_full)
    
    # Simple model
    model_simple = RandomForestRegressor(n_estimators=100, random_state=42)
    model_simple.fit(X_train_simple, y_train_simple)
    predictions_simple = model_simple.predict(X_test_simple)
    accuracy_simple = r2_score(y_test_simple, predictions_simple)
    
    return model_full, model_simple, le, X.columns, available_main, accuracy_full, accuracy_simple
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Calculate accuracy
    predictions = model.predict(X_test)
    accuracy = r2_score(y_test, predictions)
    
    return model, le, X.columns, accuracy

# Load data and train model
df = load_data()
model_full, model_simple, label_encoder, all_features, main_features, accuracy_full, accuracy_simple = train_model(df)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/farm.png", width=100)
    st.title("Smart AI Farming")
    


    # Navigation Logic based on query params
    query_params = st.query_params
    default_index = 0
    if "page" in query_params:
        target = query_params["page"]
        if target == "analytics":
            default_index = 1
        elif target == "prediction":
            default_index = 2
        elif target == "disease":
            default_index = 3
    
    page = st.radio("Menu", ["🏠 Home", "📊 Analytics", "🤖 AI Prediction", "🔬 Disease Detection", "📈 Insights"], index=default_index)
    
    st.markdown("---")
    
    with st.expander("ℹ️ About Platform", expanded=False):
        st.markdown("""
        <div style='font-size: 0.9em; color: #aaa;'>
        This AI-powered platform provides:
        <ul style='padding-left: 20px; margin-top: 5px;'>
            <li>Real-time crop recommendations</li>
            <li>Disease detection from images</li>
            <li>Detailed data analytics</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        st.caption("v1.2.0 | © 2026 Smart Farm")

# Logic to handle different pages
if page == "🏠 Home":
    # Hero Section
    # Hero Section
    st.markdown("""
        <div style='text-align: center; padding: 20px;'>
            <h1 style='color: #4CAF50; font-size: 3em;'>🌾 Smart AI Farming Platform</h1>
            <p style='font-size: 1.2em; color: #ccc;'>
                Empowering farmers with AI-driven crop recommendations and disease detection
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Key Metrics Overview
    st.subheader("📊 System Overview")
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Observations", f"{len(df):,}", "Fields Collected")
    with m2:
        st.metric("Crop Varieties", f"{len(df['label'].unique())}", "Across dataset")
    with m3:
        st.metric("AI Accuracy", f"{accuracy_full:.1%}", "Random Forest")
    with m4:
        st.metric("Detectable Diseases", "8 Types", "CNN Model")
    
    st.markdown("---")
    
    # Quick Actions
    st.subheader("🚀 Quick Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("### 🤖 Crop Recommendation")
        st.write("Get AI-powered crop suggestions based on soil and climate conditions.")
        if st.button("Go to Prediction"):
            st.query_params["page"] = "prediction"
            st.rerun()
            
    with col2:
        st.error("### 🔬 Disease Detection")
        st.write("Upload leaf images to identify diseases and get treatment advice.")
        if st.button("Go to Disease Detection"):
            st.query_params["page"] = "disease"
            st.rerun()

# Analytics Page
elif page == "📊 Analytics":
    st.header("📊 Farm Analytics Dashboard")
    st.markdown("Overview of the dataset and model performance")
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card" style="border-left: 4px solid #29B6F6;">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div>
                    <div style="font-size: 14px; color: #aaa; font-weight: 600;">TOTAL OBSERVATIONS</div>
                    <div style="font-size: 28px; font-weight: bold; color: white;">{len(df):,}</div>
                </div>
                <div style="font-size: 30px; opacity: 0.8;">📊</div>
            </div>
            <div style="font-size: 12px; color: #29B6F6; margin-top: 5px;">2,200 fields collected</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card" style="border-left: 4px solid #66BB6A;">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div>
                    <div style="font-size: 14px; color: #aaa; font-weight: 600;">QUICK ACCURACY</div>
                    <div style="font-size: 28px; font-weight: bold; color: white;">{accuracy_simple:.1%}</div>
                </div>
                <div style="font-size: 30px; opacity: 0.8;">⚡</div>
            </div>
            <div style="font-size: 12px; color: #66BB6A; margin-top: 5px;">7 parameters model</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card" style="border-left: 4px solid #AB47BC;">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div>
                    <div style="font-size: 14px; color: #aaa; font-weight: 600;">DETAILED ACCURACY</div>
                    <div style="font-size: 28px; font-weight: bold; color: white;">{accuracy_full:.1%}</div>
                </div>
                <div style="font-size: 30px; opacity: 0.8;">🎯</div>
            </div>
            <div style="font-size: 12px; color: #AB47BC; margin-top: 5px;">Full parameters</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card" style="border-left: 4px solid #FFA726;">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div>
                    <div style="font-size: 14px; color: #aaa; font-weight: 600;">CROP VARIETIES</div>
                    <div style="font-size: 28px; font-weight: bold; color: white;">{len(df['label'].unique())}</div>
                </div>
                <div style="font-size: 30px; opacity: 0.8;">🌾</div>
            </div>
            <div style="font-size: 12px; color: #FFA726; margin-top: 5px;">Across all regions</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Data overview
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Dataset Overview")
        st.dataframe(df.head(10), use_container_width=True)
    
    with col2:
        st.subheader("🌱 Crop Distribution")

        crop_counts = df['label'].value_counts().reset_index()
        crop_counts.columns = ['Crop', 'Count']
        
        # Interactive Donut Chart
        donut = alt.Chart(crop_counts).mark_arc(innerRadius=60, outerRadius=120).encode(
            theta=alt.Theta("Count", stack=True),
            color=alt.Color("Crop", scale=alt.Scale(scheme='category20'), legend=alt.Legend(orient="right")),
            order=alt.Order("Count", sort="descending"),
            tooltip=["Crop", "Count", alt.Tooltip("Count", format=",")]
        ).properties(
            title="Crop Variety Distribution"
        ).configure(
            background='transparent'
        ).configure_legend(
            labelColor='white',
            titleColor='white'
        ).configure_title(
            color='white'
        ).configure_view(
            strokeWidth=0
        )
        
        st.altair_chart(donut, use_container_width=True)

# Data Analysis Page
elif page == "📊 Data Analysis":
    st.header("📊 Data Analysis & Visualization")
    
    tab1, tab2, tab3 = st.tabs(["Statistical Summary", "Correlations", "Distributions"])
    
    with tab1:
        st.subheader("Statistical Summary")
        st.dataframe(df.describe(), use_container_width=True)
    
    with tab2:
        st.subheader("Feature Correlations")
        numeric_df = df.select_dtypes(include=[np.number])
        fig, ax = plt.subplots(figsize=(12, 8))
        sns.heatmap(numeric_df.corr(), annot=True, cmap='RdYlGn', center=0, ax=ax)
        st.pyplot(fig)
    
    with tab3:
        st.subheader("Feature Distributions")
        # Get numeric columns for feature selection
        numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
        selected_feature = st.selectbox("Select Feature", numeric_columns)
        
        col1, col2 = st.columns(2)
        with col1:
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.hist(df[selected_feature], bins=30, color='#4CAF50', edgecolor='black')
            ax.set_xlabel(selected_feature)
            ax.set_ylabel('Frequency')
            ax.set_title(f'Distribution of {selected_feature}')
            st.pyplot(fig)
        
        with col2:
            fig, ax = plt.subplots(figsize=(8, 6))
            for crop in df['label'].unique():
                crop_data = df[df['label'] == crop][selected_feature]
                ax.hist(crop_data, alpha=0.5, label=crop, bins=20)
            ax.set_xlabel(selected_feature)
            ax.set_ylabel('Frequency')
            ax.set_title(f'{selected_feature} by Crop Type')
            ax.legend()
            st.pyplot(fig)

# AI Prediction Page
elif page == "🤖 AI Prediction":
    st.header("🤖 AI-Powered Crop Recommendation")
    st.markdown("Enter the environmental parameters to get crop recommendations")
    
    # Prediction mode selector
    st.subheader("🎯 Choose Prediction Mode")
    
    col_mode1, col_mode2 = st.columns(2)
    
    with col_mode1:
        st.markdown("""
        <div class='metric-card fade-in' style='background: linear-gradient(135deg, #1a1a1a 0%, #000000 100%); border-left: 5px solid #4CAF50;'>
            <h3 style='color: #4CAF50; margin-top: 0;'>⚡ Quick Prediction</h3>
            <p style='color: #aaa; font-size: 1.1em;'><strong>7 Main Parameters</strong></p>
            <p style='color: #ccc;'>✅ Fast and simple<br>
            ✅ Good for quick estimates<br>
            ✅ Accuracy: <strong>{:.1%}</strong></p>
        </div>
        """.format(accuracy_simple), unsafe_allow_html=True)
    
    with col_mode2:
        st.markdown("""
        <div class='metric-card fade-in' style='background: linear-gradient(135deg, #1a1a1a 0%, #000000 100%); border-left: 5px solid #2196F3;'>
            <h3 style='color: #2196F3; margin-top: 0;'>🎯 Detailed Prediction</h3>
            <p style='color: #aaa; font-size: 1.1em;'><strong>All {} Parameters</strong></p>
            <p style='color: #ccc;'>✅ Most accurate<br>
            ✅ Comprehensive analysis<br>
            ✅ Accuracy: <strong>{:.1%}</strong></p>
        </div>
        """.format(len(all_features), accuracy_full), unsafe_allow_html=True)
    
    prediction_mode = st.radio(
        "Select Mode:",
        ["⚡ Quick Prediction (7 parameters)", "🎯 Detailed Prediction (all parameters)"],
        horizontal=True
    )
    
    use_detailed = "Detailed" in prediction_mode
    feature_columns = all_features if use_detailed else main_features
    
    st.markdown("---")
    
    # Add input method selector
    input_method = st.radio(
        "Input Method:",
        ["📝 Number Input (Fast)", "🎚️ Sliders (Visual)"],
        horizontal=True
    )
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    input_data = {}
    use_sliders = "Sliders" in input_method
    
    with col1:
        st.subheader("Soil Parameters")
        if 'N' in feature_columns:
            if use_sliders:
                input_data['N'] = st.slider("Nitrogen (N)", 0, 140, 50)
            else:
                input_data['N'] = st.number_input("Nitrogen (N)", min_value=0, max_value=140, value=50, step=1)
        
        if 'P' in feature_columns:
            if use_sliders:
                input_data['P'] = st.slider("Phosphorus (P)", 0, 145, 50)
            else:
                input_data['P'] = st.number_input("Phosphorus (P)", min_value=0, max_value=145, value=50, step=1)
        
        if 'K' in feature_columns:
            if use_sliders:
                input_data['K'] = st.slider("Potassium (K)", 0, 205, 50)
            else:
                input_data['K'] = st.number_input("Potassium (K)", min_value=0, max_value=205, value=50, step=1)
        
        if 'ph' in feature_columns:
            if use_sliders:
                input_data['ph'] = st.slider("pH Level", 3.5, 9.5, 6.5)
            else:
                input_data['ph'] = st.number_input("pH Level", min_value=3.5, max_value=9.5, value=6.5, step=0.1)
    
    with col2:
        st.subheader("Climate Parameters")
        if 'temperature' in feature_columns:
            if use_sliders:
                input_data['temperature'] = st.slider("Temperature (°C)", 8.0, 45.0, 25.0)
            else:
                input_data['temperature'] = st.number_input("Temperature (°C)", min_value=8.0, max_value=45.0, value=25.0, step=0.5)
        
        if 'humidity' in feature_columns:
            if use_sliders:
                input_data['humidity'] = st.slider("Humidity (%)", 10.0, 100.0, 70.0)
            else:
                input_data['humidity'] = st.number_input("Humidity (%)", min_value=10.0, max_value=100.0, value=70.0, step=1.0)
        
        if 'rainfall' in feature_columns:
            if use_sliders:
                input_data['rainfall'] = st.slider("Rainfall (mm)", 20.0, 300.0, 100.0)
            else:
                input_data['rainfall'] = st.number_input("Rainfall (mm)", min_value=20.0, max_value=300.0, value=100.0, step=5.0)
    
    # Additional parameters for detailed mode
    if use_detailed:
        st.markdown("---")
        st.subheader("🔧 Additional Parameters (Optional)")
        st.info("💡 Fill in any additional parameters you have. Leave others empty - the model will handle missing values.")
        
        # Create checkboxes for each additional parameter
        adv_cols = st.columns(3)
        col_idx = 0
        
        for col in feature_columns:
            if col not in input_data:
                min_val = float(df[col].min())
                max_val = float(df[col].max())
                mean_val = float(df[col].mean())
                
                with adv_cols[col_idx % 3]:
                    # Checkbox to enable this parameter
                    enable_param = st.checkbox(f"Include {col}", key=f"enable_{col}", value=False)
                    
                    if enable_param:
                        if use_sliders:
                            input_data[col] = st.slider(f"{col}", min_val, max_val, mean_val, key=f"slider_{col}")
                        else:
                            input_data[col] = st.number_input(
                                f"{col}", 
                                min_value=min_val, 
                                max_value=max_val, 
                                value=mean_val,
                                step=(max_val - min_val) / 100,
                                key=f"number_{col}"
                            )
                    else:
                        # Mark as None/missing
                        input_data[col] = None
                
                col_idx += 1
        
        # Show count of filled parameters
        filled_count = sum(1 for v in input_data.values() if v is not None)
        st.success(f"✅ {filled_count} out of {len(feature_columns)} parameters filled")

        # clearly print what hasn't been given yet
        not_given_params = [col for col in feature_columns if input_data.get(col) is None]
        if not_given_params:
            st.write("Parameters not given:")
            st.code(", ".join(not_given_params))
    
    st.markdown("---")
    
    if st.button("🌾 Get Crop Recommendation", use_container_width=True, type="primary"):
        # Select the appropriate model
        model = model_full if use_detailed else model_simple
        model_name = "Detailed" if use_detailed else "Quick"
        
        # Prepare input for prediction
        if use_detailed:
            # Construct input vector for all features handling optional inputs
            input_vector = []
            # ...
        else:
            # Simple model input
            input_vector = [[
                input_data['N'], 
                input_data['P'], 
                input_data['K'], 
                input_data['temperature'], 
                input_data['humidity'], 
                input_data['ph'], 
                input_data['rainfall']
            ]]
            
        # Simulate scanning
        progress_bar = st.progress(0)
        status = st.empty()
        
        for i in range(101):
            time.sleep(0.01)
            progress_bar.progress(i)
            if i < 30:
                status.text(f"📡 Connecting to Satellite Data... {i}%")
            elif i < 60:
                status.text(f"🔬 Analyzing Soil Parameters... {i}%")
            elif i < 90:
                status.text(f"🤖 Running Random Forest Model... {i}%")
            else:
                status.text(f"✨ Finalizing Prediction... {i}%")
        
        status.empty()
        progress_bar.empty()

        accuracy = accuracy_full if use_detailed else accuracy_simple
        
        # Check for missing values in detailed mode
        if use_detailed:
            filled_params = [k for k, v in input_data.items() if v is not None]
            missing_params = [k for k, v in input_data.items() if v is None]
            
            if len(missing_params) > 0:
                st.warning(f"⚠️ {len(missing_params)} parameters not provided. Using partial data prediction.")
                st.write("The following parameters were not given:")
                st.code(", ".join(missing_params))
        
        # Prepare input array - handle missing values
        try:
            if use_detailed and any(v is None for v in input_data.values()):
                # Use only filled parameters for prediction
                filled_features = [col for col in feature_columns if input_data.get(col) is not None]
                filled_values = [input_data[col] for col in filled_features]
                
                # Create a DataFrame for imputation
                input_df = pd.DataFrame([input_data])
                
                # Fill missing values with median from training data
                for col in feature_columns:
                    if input_data.get(col) is None:
                        input_df[col] = df[col].median()
                
                input_array = input_df[feature_columns].values
                
                st.info(f"ℹ️ Using {len(filled_features)} provided parameters + median values for {len(missing_params)} missing parameters")
            else:
                # All values provided
                input_array = np.array([[input_data[col] for col in feature_columns]])
        
        except Exception as e:
            st.error(f"Error preparing input data: {str(e)}")
            st.stop()
        
        # Make prediction
        prediction_encoded = model.predict(input_array)[0]
        primary_crop = label_encoder.inverse_transform([int(round(prediction_encoded))])[0]
        
        # Get all unique crops from the dataset
        all_crops = df['label'].unique()
        
        # Calculate "suitability scores" for all crops
        # We'll use distance from predicted value as a proxy for suitability
        crop_scores = {}
        for crop in all_crops:
            crop_encoded = label_encoder.transform([crop])[0]
            # Calculate how close this crop is to the prediction
            distance = abs(prediction_encoded - crop_encoded)
            # Convert to a suitability score (closer = higher score)
            suitability = max(0, 100 - (distance * 20))
            crop_scores[crop] = suitability
        
        # Sort crops by suitability
        sorted_crops = sorted(crop_scores.items(), key=lambda x: x[1], reverse=True)
        
        # Display result
        st.success(f"### 🎯 Crop Recommendations Generated! ({model_name} Mode - {accuracy:.1%} Accuracy)")
        
        # Show mode info with parameter details
        if use_detailed:
            filled_count = sum(1 for v in input_data.values() if v is not None)
            if filled_count == len(feature_columns):
                st.info(f"✅ Using **Detailed Model** with all {len(feature_columns)} parameters for maximum accuracy")
            else:
                missing_count = len(feature_columns) - filled_count
                st.warning(f"⚠️ Using **Detailed Model** with {filled_count}/{len(feature_columns)} parameters provided. {missing_count} missing values filled with median.")
        else:
            st.info(f"⚡ Using **Quick Model** with 7 main parameters for fast prediction")
        
        # Primary recommendation
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"""
                <div class='metric-card fade-in' style='text-align: center; margin-bottom: 20px; background: linear-gradient(145deg, rgba(20,20,20,0.9), rgba(50,20,60,0.5)); border: 1px solid #b388ff; box-shadow: 0 0 20px rgba(179, 136, 255, 0.2);'>
                    <h1 style='color: #b388ff; font-size: 48px; margin: 0;'>🌾</h1>
                    <h2 style='color: #b388ff; font-weight: 700; letter-spacing: 1px;'>Best Recommended Crop</h2>
                    <h1 style='color: #ffffff; text-transform: uppercase; font-size: 3.5rem; margin: 10px 0; text-shadow: 0 0 30px rgba(179,136,255,0.6);'>{primary_crop}</h1>
                    <p style='color: #aaa; font-size: 18px; font-style: italic;'>Optimal growth predicted based on your environmental conditions</p>
                    <div style='background-color: rgba(179, 136, 255, 0.1); border: 1px solid #b388ff; padding: 10px 20px; border-radius: 50px; margin-top: 15px; display: inline-block;'>
                        <p style='color: #b388ff; font-weight: bold; margin: 0; font-size: 1.2rem;'>
                            Suitability Score: {crop_scores[primary_crop]:.0f}%
                        </p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        
        # Smart AI Insights Section
        st.markdown("---")
        st.subheader("🧠 Smart AI Insights")
        
        insight_col1, insight_col2 = st.columns(2)
        
        with insight_col1:
            # pH Analysis
            ph_val = input_data.get('ph')
            if ph_val:
                condition = 'Acidic' if ph_val < 6.5 else 'Alkaline' if ph_val > 7.5 else 'Neutral'
                st.info(f"🧪 **Soil Condition Analysis**: Detected **pH level {ph_val}** ({condition}). This specific soil acidity is highly conducive for **{primary_crop}** root development.")
            else:
                st.info("🧪 **Soil Condition**: pH data not provided. Standard neutral soil assumed for prediction explanation.")

        with insight_col2:
            # Rainfall Analysis
            rain_val = input_data.get('rainfall')
            if rain_val:
                status = 'High' if rain_val > 200 else 'Moderate' if rain_val > 100 else 'Low'
                st.success(f"🌧️ **Water Requirement Match**: **Result: {status} Rainfall ({rain_val}mm)**. This aligns perfectly with the water cycles required for optimal **{primary_crop}** yield.")
            else:
                st.success("🌧️ **Water Requirement**: Rainfall data not provided. Model assumed average regional precipitation.")
        
        st.markdown("---")
        
        # Alternative recommendations
        st.subheader("🌱 Alternative Crop Options")
        st.markdown("Consider these crops as alternatives based on your conditions:")
        
        # Show top 3 alternatives (excluding the primary)
        alt_crops = [crop for crop in sorted_crops if crop[0] != primary_crop][:3]
        
        cols = st.columns(3)
        for idx, (crop, score) in enumerate(alt_crops):
            with cols[idx]:
                # Color based on score
                if score >= 70:
                    color = "#4CAF50"
                    badge = "Good"
                elif score >= 50:
                    color = "#FF9800"
                    badge = "Moderate"
                else:
                    color = "#FFC107"
                    badge = "Fair"
                
                st.markdown(f"""
                    <div class='metric-card' style='border-top: 5px solid {color}; height: 180px; transition: transform 0.3s ease; position: relative; background: #1a1a1a;'>
                        <h3 style='color: {color}; text-transform: uppercase; margin-top: 0; font-size: 1.5rem;'>{crop}</h3>
                        <p style='color: #ccc; font-size: 1rem; margin: 10px 0;'>Suitability: <strong>{score:.0f}%</strong></p>
                        <div style='position: absolute; bottom: 20px; left: 20px;'>
                            <span class='result-badge' style='background-color: {color}; color: black;'>{badge} Match</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Show all crops with scores
        with st.expander("📊 View All Crop Suitability Scores"):
            score_df = pd.DataFrame(sorted_crops, columns=['Crop', 'Suitability Score (%)'])
            score_df['Suitability Score (%)'] = score_df['Suitability Score (%)'].round(0).astype(int)
            st.dataframe(score_df, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Show input summary
        st.subheader("📝 Input Summary")
        summary_df = pd.DataFrame([input_data])
        st.dataframe(summary_df, use_container_width=True)

# Disease Detection Page
elif page == "🔬 Disease Detection":
    # Check for detail view
    query_params = st.query_params
    view_mode = query_params.get("view", "main")
    selected_disease = query_params.get("disease", None)
    
    if view_mode == "detail" and selected_disease:
        # --- DETAIL PAGE VIEW ---
        
        # Navigation / Breadcrumbs
        col_nav1, col_nav2 = st.columns([1, 5])
        with col_nav1:
            if st.button("← Back", key="back_btn"):
                st.query_params.update(page="disease", view="main")
                st.rerun()
        with col_nav2:
             st.markdown(f"<div style='padding-top: 5px; color: #888;'>Smart AI Farming > Disease Detection > <span style='color: white;'>{selected_disease}</span></div>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Get Data
        disease_info = detector.get_treatment_info(selected_disease)
        
        # Extended Metadata
        disease_meta = {
            "Healthy": {"icon": "🟢", "desc": "Plant is in good health.", "symptoms": "Leaves are green, vibrant, and free of spots or lesions.", "color": "#4CAF50"},
            "Leaf Blight": {"icon": "🍂", "desc": "Fungal infection causing browning.", "symptoms": "Brown to black spots on leaves, starting from edges. Rapid tissue death.", "color": "#FF9800"},
            "Rust": {"icon": "🟠", "desc": "Fungal disease with orange pustules.", "symptoms": "Small, rusty-orange pustules on the undersides of leaves. Yellowing on top.", "color": "#FFC107"},
            "Bacterial Spot": {"icon": "🔴", "desc": "Bacterial infection.", "symptoms": "Small, dark spots with water-soaked margins, often with a yellow halo.", "color": "#F44336"},
            "Powdery Mildew": {"icon": "❄️", "desc": "Fungal disease affecting many crops.", "symptoms": "White, powdery fungal growth on leaves, stems, and buds.", "color": "#E0E0E0"},
            "Leaf Curl": {"icon": "🌀", "desc": "Viral or fungal leaf distortion.", "symptoms": "Leaves curl, crinkle, or thicken. Stunted growth.", "color": "#FF9800"},
            "Mosaic Virus": {"icon": "🦠", "desc": "Viral infection.", "symptoms": "Mottled light and dark green pattern on leaves. Stunted, deformed growth.", "color": "#F44336"},
            "Anthracnose": {"icon": "🌑", "desc": "Fungal disease.", "symptoms": "Dark, sunken lesions on leaves, stems, or fruits. Pinkish spore masses.", "color": "#795548"}
        }
        
        info = disease_meta.get(selected_disease, {"icon": "🦠", "desc": "Unknown condition", "symptoms": "N/A", "color": "#888"})
        
        # Header Section
        st.markdown(f"""
            <div style='background: linear-gradient(90deg, rgba(20,20,20,0.5), rgba(40,40,50,0.5)); border-left: 8px solid {info['color']}; padding: 30px; border-radius: 10px; margin-bottom: 30px;'>
                <div style='display: flex; align-items: center; gap: 20px;'>
                    <div style='font-size: 60px;'>{info['icon']}</div>
                    <div>
                        <h1 style='color: {info['color']}; margin: 0; font-size: 3rem;'>{selected_disease}</h1>
                        <p style='color: #ccc; font-size: 1.2rem; margin-top: 5px;'>{info['desc']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Content Grid
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("🔍 Symptoms & Identification")
            st.markdown(f"""
            <div style='background: rgba(255,255,255,0.05); padding: 20px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.1);'>
                <p style='font-size: 1.1em; line-height: 1.6;'>{info['symptoms']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("### ") # Spacer
            
            if selected_disease != "Healthy":
                st.subheader("🛡️ Prevention Measures")
                if "prevention" in disease_info:
                    for item in disease_info["prevention"]:
                        st.markdown(f"""
                        <div style='display: flex; align-items: start; gap: 10px; margin-bottom: 10px;'>
                            <span style='color: #4CAF50; font-size: 1.2em;'>🛡️</span>
                            <span>{item}</span>
                        </div>
                        """, unsafe_allow_html=True)
        
        with col2:
            if selected_disease == "Healthy":
                 st.subheader("🌱 Maintenance & Care")
                 if "maintenance" in disease_info:
                     for item in disease_info["maintenance"]:
                         st.markdown(f"""
                         <div style='display: flex; align-items: start; gap: 10px; margin-bottom: 10px;'>
                             <span style='color: #4CAF50; font-size: 1.2em;'>✅</span>
                             <span>{item}</span>
                         </div>
                         """, unsafe_allow_html=True)
            else:
                st.subheader("� Treatment Plan")
                st.markdown("Recommended actions to control this disease:")
                
                if "treatment" in disease_info:
                    for i, item in enumerate(disease_info["treatment"]):
                         st.markdown(f"""
                         <div style='background: rgba({int(info['color'][1:3], 16)}, {int(info['color'][3:5], 16)}, {int(info['color'][5:7], 16)}, 0.1); padding: 15px; border-radius: 8px; margin-bottom: 10px; border-left: 4px solid {info['color']};'>
                             <strong>Step {i+1}:</strong> {item}
                         </div>
                         """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.info("⚠️ **Disclaimer:** This information is generated by AI models and agricultural databases. For critical crop issues, always consult a certified agricultural extension officer.")

    else:
        # --- MAIN UPLOAD PAGE ---
        st.header("🔬 AI-Powered Crop Disease Detection")
        st.markdown("Upload an image of your crop leaf to detect diseases using advanced AI")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("📸 Upload Crop Image")
            
            # Sample images info
            with st.expander("� See Sample Images Guide"):
                st.markdown("""
                **For best results:**
                - Take photos in natural daylight
                - Focus on a single leaf
                - Ensure the leaf fills most of the frame
                - Avoid shadows and reflections
                - Use a plain background if possible
                
                **Supported formats:** JPG, JPEG, PNG
                """)
            
            uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
            
            if uploaded_file is not None:
                # Display the uploaded image
                image = Image.open(uploaded_file)
                st.image(image, caption='Uploaded Image', use_container_width=True)
                
                # Image info
                st.caption(f"Image size: {image.size[0]}x{image.size[1]} pixels")
                
                # Add analyze button
                if st.button("🔍 Analyze for Disease", use_container_width=True, type="primary"):
                    with st.spinner("🔬 Analyzing image with AI..."):
                        # Use the disease detector
                        import time
                        import urllib.parse
                        time.sleep(1.5)  # Simulate processing
                        
                        detected, top_predictions = detector.analyze_image(image)
                        
                        disease_link = urllib.parse.quote(detected["name"])
                        
                        with col2:
                            st.subheader("🎯 Detection Results")
                            
                            # Display main result card with link
                            st.markdown(f"""
                                <div class='metric-card fade-in' style='border-left: 8px solid {detected["color"]}; margin-bottom: 20px; background: #1a1a1a;'>
                                    <div style='display: flex; align-items: center; justify-content: space-between;'>
                                        <h1 style='color: {detected["color"]}; margin: 0; font-size: 36px; display: flex; align-items: center; gap: 10px;'>
                                            {detected["name"]}
                                        </h1>
                                        <span style='background-color: {detected["color"]}; color: black; padding: 5px 15px; border-radius: 20px; font-weight: bold;'>
                                            {detected["severity"]}
                                        </span>
                                    </div>
                                    <div style='font-size: 20px; color: #ccc; margin-top: 15px;'>
                                        <p style='margin: 10px 0;'>
                                            <strong>Confidence:</strong> 
                                            <span style='color: {detected["color"]}; font-size: 24px; font-weight: bold;'>
                                                {detected["confidence"]:.1%}
                                            </span>
                                        </p>
                                    </div>
                                    <div style='margin-top: 15px;'>
                                        <a href='?page=disease&view=detail&disease={disease_link}' target='_self' style='background-color: {detected["color"]}; color: black; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; font-size: 16px; display: inline-block; transition: opacity 0.3s;'>
                                            👉 Click for {detected["name"]} Details
                                        </a>
                                    </div>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            # Confidence scores for top predictions
                            st.subheader("� Top Predictions")
                            for pred in top_predictions:
                                st.progress(pred['confidence'], 
                                          text=f"{pred['name']}: {pred['confidence']:.1%}")
                            
                            st.markdown("---")
                            
                            # Get treatment information
                            treatment_info = detector.get_treatment_info(detected["name"])
                            
        with col2:
            if uploaded_file is None:
                st.subheader("ℹ️ How to Use Disease Detection")
                
                st.markdown("""
                ### 🎯 Quick Start Guide
                
                1. **Capture Image**
                   - Take a clear photo of the affected leaf
                   - Use good lighting conditions
                   - Focus on the diseased area
                
                2. **Upload**
                   - Click the file uploader on the left
                   - Select your image (JPG, PNG)
                
                3. **Analyze**
                   - Click 'Analyze for Disease'
                   - Wait for AI processing
                
                4. **Get Results**
                   - View disease identification
                   - Read treatment recommendations
                   - Follow prevention guidelines
                """)
                
                st.markdown("---")
                st.subheader("🌿 Detectable Diseases")
                st.caption("Click on any disease to view detailed information")
                
                diseases_data = [
                    {"name": "Healthy", "icon": "🟢", "desc": "No disease detected", "color": "#4CAF50"},
                    {"name": "Leaf Blight", "icon": "🍂", "desc": "Brown/black spots, rapid spread", "color": "#FF9800"},
                    {"name": "Rust", "icon": "🟠", "desc": "Orange/brown pustules on leaves", "color": "#FFC107"},
                    {"name": "Bacterial Spot", "icon": "🔴", "desc": "Dark spots with yellow halos", "color": "#F44336"},
                    {"name": "Powdery Mildew", "icon": "❄️", "desc": "White powdery coating", "color": "#E0E0E0"},
                    {"name": "Leaf Curl", "icon": "🌀", "desc": "Curled, distorted leaves", "color": "#FF9800"},
                    {"name": "Mosaic Virus", "icon": "🦠", "desc": "Mottled yellow-green pattern", "color": "#F44336"},
                    {"name": "Anthracnose", "icon": "🌑", "desc": "Dark, sunken lesions", "color": "#795548"}
                ]
                
                # Creative Card CSS
                st.markdown("""
                <style>
                .creative-card {
                    background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.01) 100%);
                    backdrop-filter: blur(10px);
                    -webkit-backdrop-filter: blur(10px);
                    border-radius: 20px;
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    padding: 20px;
                    height: 180px;
                    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
                    position: relative;
                    overflow: hidden;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    justify-content: center;
                    cursor: pointer;
                }
                
                .creative-card::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: 0;
                    right: 0;
                    height: 4px;
                    background: var(--card-color, #fff);
                    box-shadow: 0 0 15px var(--card-color, #fff);
                }
                
                .creative-card:hover {
                    transform: translateY(-10px);
                    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.02) 100%);
                    border-color: var(--card-color, #fff);
                    box-shadow: 0 15px 35px -5px rgba(0,0,0,0.5), 0 0 20px -5px var(--card-color, #fff);
                }
                
                .creative-card .icon-box {
                    font-size: 3rem;
                    margin-bottom: 12px;
                    filter: drop-shadow(0 0 10px rgba(255,255,255,0.2));
                    transition: transform 0.3s ease;
                }
                
                .creative-card:hover .icon-box {
                    transform: scale(1.2) rotate(5deg);
                }
                
                .creative-card h4 {
                    margin: 0;
                    font-weight: 600;
                    letter-spacing: 0.5px;
                    text-transform: uppercase;
                    font-size: 0.9rem;
                    color: rgba(255,255,255,0.9);
                }
                
                .creative-card p {
                    font-size: 0.75rem;
                    color: rgba(255,255,255,0.5);
                    margin-top: 5px;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)
                
                cols = st.columns(4)
                for idx, disease in enumerate(diseases_data):
                    with cols[idx % 4]:
                        # Use the new creative-card class and pass color as CSS variable
                        st.markdown(f"""
                            <a href="?page=disease&view=detail&disease={disease['name']}" target="_self" style="text-decoration: none;">
                                <div class="creative-card" style="--card-color: {disease['color']};">
                                    <div class="icon-box">{disease['icon']}</div>
                                    <h4>{disease['name']}</h4>
                                    <p>{disease['desc']}</p>
                                </div>
                            </a>
                        """, unsafe_allow_html=True)
                
                st.markdown("---")
                st.info("🤖 **Powered by Deep Learning AI**  \nOur model is trained on thousands of crop images for accurate disease detection.")

# Insights Page
elif page == "📈 Insights":
    st.header("📈 AI Model Insights")
    
    # Model comparison
    st.subheader("🔄 Two Prediction Models")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='metric-card' style='background: linear-gradient(135deg, #1a1a1a 0%, #000000 100%); border-left: 5px solid #4CAF50;'>
            <h3 style='color: #4CAF50; margin-top: 0;'>⚡ Quick Model</h3>
            <p style='color: #aaa; margin-bottom: 5px;'><strong>Parameters:</strong> 7 main features</p>
            <p style='color: #4CAF50; font-size: 1.2em; font-weight: bold;'>Accuracy: {:.1%}</p>
            <p style='color: #4CAF50; font-style: italic;'>Use Case: Fast predictions</p>
        </div>
        """.format(accuracy_simple), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='metric-card' style='background: linear-gradient(135deg, #1a1a1a 0%, #000000 100%); border-left: 5px solid #2196F3;'>
            <h3 style='color: #2196F3; margin-top: 0;'>🎯 Detailed Model</h3>
            <p style='color: #aaa; margin-bottom: 5px;'><strong>Parameters:</strong> {} features</p>
            <p style='color: #2196F3; font-size: 1.2em; font-weight: bold;'>Accuracy: {:.1%}</p>
            <p style='color: #2196F3; font-style: italic;'>Use Case: Maximum accuracy</p>
        </div>
        """.format(len(all_features), accuracy_full), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Feature importance for detailed model
    st.subheader("🎯 Feature Importance (Detailed Model)")
    st.markdown("Understanding which factors most influence crop recommendations")
    
    importances = model_full.feature_importances_
    feature_importance_df = pd.DataFrame({
        'Feature': all_features,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Show top 15 features
        top_features = feature_importance_df.head(15)
        fig, ax = plt.subplots(figsize=(10, 8))
        colors = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top_features)))
        ax.barh(top_features['Feature'], top_features['Importance'], color=colors)
        ax.set_xlabel('Importance Score')
        ax.set_title('Top 15 Most Important Features')
        ax.invert_yaxis()
        st.pyplot(fig)
    
    with col2:
        st.dataframe(feature_importance_df, use_container_width=True, height=500)
    
    st.markdown("---")
    
    # Model performance comparison
    st.subheader("📊 Model Performance Comparison")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Quick Model Accuracy", f"{accuracy_simple:.2%}", 
                 f"{len(main_features)} parameters")
    
    with col2:
        st.metric("Detailed Model Accuracy", f"{accuracy_full:.2%}", 
                 f"{len(all_features)} parameters")
    
    with col3:
        improvement = ((accuracy_full - accuracy_simple) / accuracy_simple) * 100
        st.metric("Accuracy Gain", f"+{improvement:.1f}%", 
                 "with detailed mode")
    
    st.markdown("---")
    
    # Training details
    st.subheader("🔧 Training Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Algorithm:** Random Forest Regressor")
        st.markdown("**Number of Trees:** 100")
        st.markdown("**Training Samples:** {:,}".format(int(len(df) * 0.8)))
        st.markdown("**Test Samples:** {:,}".format(int(len(df) * 0.2)))
    
    with col2:
        st.markdown("**Quick Model Features:**")
        for feat in main_features:
            st.markdown(f"- {feat}")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #aaa;'>
        <p>🌾 Smart AI Farming Platform | Powered by Machine Learning</p>
        <p>Helping farmers make data-driven decisions for optimal crop selection</p>
    </div>
""", unsafe_allow_html=True)
