import streamlit as st
import requests
import random

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="German Traffic Sign Benchmark",
    page_icon="🚦",
    layout="wide"
)

# -----------------------------
# SIGN INFORMATION
# -----------------------------
sign_info = {
    "General caution": {
        "meaning": "Drivers should proceed carefully and be alert for hazards.",
        "category": "Warning Sign"
    },
    "Stop": {
        "meaning": "Vehicle must come to a complete stop.",
        "category": "Regulatory Sign"
    },
    "Yield": {
        "meaning": "Give way to other traffic.",
        "category": "Regulatory Sign"
    },
    "No entry": {
        "meaning": "Entry of vehicles is prohibited.",
        "category": "Regulatory Sign"
    },
    "Keep right": {
        "meaning": "Vehicles must pass on the right side.",
        "category": "Mandatory Sign"
    },
    "Keep left": {
        "meaning": "Vehicles must pass on the left side.",
        "category": "Mandatory Sign"
    },
    "Road work": {
        "meaning": "Road maintenance or construction ahead.",
        "category": "Warning Sign"
    },
    "Pedestrians": {
        "meaning": "Pedestrian crossing area ahead.",
        "category": "Warning Sign"
    },
    "Children crossing": {
        "meaning": "Children may cross the road ahead.",
        "category": "Warning Sign"
    },
    "Roundabout mandatory": {
        "meaning": "Drivers must follow the roundabout direction.",
        "category": "Mandatory Sign"
    }
}

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(
        135deg,
        #0F172A 0%,
        #111827 50%,
        #1E293B 100%
    );
}

/* Hero Title */
.hero-title{
    text-align:center;
    font-size:52px;
    font-weight:800;
    color:white;
    letter-spacing:1px;
    margin-bottom:5px;
}

/* Subtitle */
.hero-subtitle{
    text-align:center;
    color:#94A3B8;
    font-size:18px;
    margin-bottom:35px;
}

/* Prediction Card */
.result-card{
    background: linear-gradient(
        135deg,
        #2563EB,
        #06B6D4
    );
    padding:25px;
    border-radius:20px;
    text-align:center;
    color:white;
    box-shadow:0 8px 30px rgba(37,99,235,0.35);
    margin-bottom:15px;
}

/* Information Card */
.info-card{
    background:#1E293B;
    border:1px solid rgba(255,255,255,0.08);
    padding:22px;
    border-radius:20px;
    color:white;
    box-shadow:0 4px 20px rgba(0,0,0,0.25);
}

/* Upload Area */
[data-testid="stFileUploader"]{
    background:#111827;
    border-radius:15px;
    padding:10px;
    border:2px dashed #3B82F6;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(
        180deg,
        #0F172A,
        #111827
    );
}

/* Metrics */
[data-testid="metric-container"]{
    background:#1E293B;
    border:1px solid rgba(255,255,255,0.08);
    padding:15px;
    border-radius:18px;
    box-shadow:0 4px 15px rgba(0,0,0,0.2);
}

/* Predict Button */
.stButton > button{
    width:100%;
    background:linear-gradient(
        135deg,
        #2563EB,
        #06B6D4
    );
    color:white;
    border:none;
    border-radius:12px;
    padding:12px;
    font-weight:600;
    transition:0.3s;
}

.stButton > button:hover{
    transform:translateY(-2px);
    box-shadow:0 8px 20px rgba(37,99,235,0.4);
}

/* Progress Bar */
.stProgress > div > div{
    background:linear-gradient(
        90deg,
        #06B6D4,
        #2563EB
    );
}

/* Footer */
.footer{
    text-align:center;
    color:#94A3B8;
    margin-top:50px;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🚘 Project Information")

st.sidebar.info("""
### Technology Stack

- TensorFlow / Keras
- CNN Architecture
- Flask REST API
- Streamlit Frontend
- GTSRB Dataset

### Workflow

Image Upload
⬇
Flask API
⬇
CNN Model
⬇
Prediction
⬇
Result Display
""")

#vehicle speed initaialization
if "vehicle_speed" not in st.session_state:
    st.session_state.vehicle_speed = random.randint(20, 120)

if "weather" not in st.session_state:
    st.session_state.weather = random.choice(
        ["Sunny", "Rainy", "Foggy", "Snowy"]
    )
# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    '<div class="hero-title">🚦 German Traffic Sign Benchmark System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">Deep Learning Based Traffic Sign Classification using CNN</div>',
    unsafe_allow_html=True
)

# -----------------------------
# DASHBOARD METRICS
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model Accuracy", "97.4%")

with col2:
    st.metric("Classes", "43")

with col3:
    st.metric("Dataset Images", "50K+")

st.divider()


#random values for speed and weather section

st.markdown("## 🚗 Vehicle Simulation Parameters")

col1, col2, col3 = st.columns([2,2,1])

with col1:
    st.metric(
        "Current Speed",
        f"{st.session_state.vehicle_speed} km/h"
    )

with col2:
    st.metric(
        "Weather Condition",
        st.session_state.weather
    )

with col3:

    if st.button("🔄 Refresh"):

        st.session_state.vehicle_speed = random.randint(20,120)

        st.session_state.weather = random.choice(
            [
                "Sunny",
                "Rainy",
                "Foggy",
                "Snowy"
            ]
        )

        st.rerun()

st.divider()
# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader(
    "📤 Upload Traffic Sign Image",
    type=["jpg", "jpeg", "png"]
)

# -----------------------------
# PREDICTION
# -----------------------------
if uploaded_file is not None:

    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.image(
            uploaded_file,
            caption="Uploaded Traffic Sign",
            use_container_width=True
        )

    with col_right:

        st.markdown("### 🔍 AI Analysis")

        if st.button("Predict Sign"):

            with st.spinner("Analyzing Image..."):

                response = requests.post(
                    "http://127.0.0.1:5000/predict",
                    files={"image": uploaded_file},
                    data={
                        "speed": st.session_state.vehicle_speed,
                        "weather": st.session_state.weather
                    }
                )

                result = response.json()

                prediction = result["prediction"]
                confidence = result["confidence"]

                speed = result.get("speed", "N/A")
                weather = result.get("weather", "N/A")
                action = result.get("action", "N/A")
                recommendation = result.get("recommendation", "N/A")

            # -----------------------------
            # PREDICTION CARD
            # -----------------------------
            st.markdown(
                f"""
                <div class="result-card">
                    <h3>🚦 Prediction</h3>
                    <h2>{prediction}</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.metric(
                "Confidence Score",
                f"{confidence}%"
            )

            st.progress(min(int(confidence), 100))

            # -----------------------------
            # CONFIDENCE STATUS
            # -----------------------------
            if confidence >= 90:
                st.success("✅ High Confidence Detection")

            elif confidence >= 70:
                st.warning("⚠ Medium Confidence Detection")

            else:
                st.error("❌ Low Confidence Detection")

            # -----------------------------
            # SIGN DETAILS
            # -----------------------------
            if prediction in sign_info:

                st.markdown(
                    f"""
                    <div class="info-card">
                    <h4>📖 Sign Information</h4>

                    <b>Meaning:</b><br>
                    {sign_info[prediction]['meaning']}

                    <br><br>

                    <b>Category:</b><br>
                    {sign_info[prediction]['category']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.info(
                    "ℹ Traffic sign details are not available for this class."
                )

            # -----------------------------
            # DRIVER ASSISTANCE SYSTEM
            # -----------------------------
            st.markdown("### 🚗 Driver Assistance Recommendation")

            if "Reduce" in action:
                st.warning(f"⚠ {action}")

            elif "Stop" in action:
                st.error(f"🛑 {action}")

            else:
                st.success(f"✅ {action}")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Current Speed", f"{speed} km/h")

            with col2:
                st.metric("Weather", weather)

            st.info(recommendation)
st.divider()



# -----------------------------
# FOOTER
# -----------------------------
st.markdown(
    """
    <div class="footer">
    Built using TensorFlow, Flask & Streamlit | AI Internship Project | Nihal Karkera
    </div>
    """,
    unsafe_allow_html=True
)