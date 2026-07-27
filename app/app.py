import streamlit as st
import joblib
from pathlib import Path

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI House Price Prediction",
    page_icon="🏡",
    layout="wide"
)


st.markdown("""
<style>

.main-title{
    font-size:52px;
    font-weight:900;
    color:white;
    text-align:center;
    margin-bottom:5px;
}

.sub-title{
    font-size:22px;
    color:#c9d1d9;
    text-align:center;
    margin-bottom:40px;
}

.prediction-card{
    background:linear-gradient(135deg,#2563eb,#1e40af);
    padding:30px;
    border-radius:20px;
    text-align:center;
    color:white;
    margin-top:25px;
    margin-bottom:25px;
}

.metric-card{
    background:#1f2937;
    padding:20px;
    border-radius:15px;
    text-align:center;
    color:white;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:50px;
}

</style>
""", unsafe_allow_html=True)




# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main{
    background:#0f172a;
}

h1{
    font-size:55px !important;
    font-weight:800 !important;
    color:white !important;
}

h3{
    font-size:32px !important;
    color:#60a5fa !important;
}

p,label{
    font-size:18px !important;
}

[data-testid="stMetricValue"]{
    font-size:28px !important;
}

.stButton>button{
    width:100%;
    height:60px;
    font-size:24px;
    font-weight:bold;
    border-radius:15px;
    background:#2563eb;
    color:white;
}

.stButton>button:hover{
    background:#1d4ed8;
}

.result-box{
    background:#16a34a;
    color:white;
    padding:25px;
    border-radius:15px;
    text-align:center;
    font-size:34px;
    font-weight:bold;
}

html, body, [class*="css"]{
    font-size:20px;
}

label{
    font-size:20px !important;
    font-weight:bold;
}

button{
    font-size:22px !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.markdown("""
<div class="main-title">
🏡 AI House Price Prediction
</div>

<div class="sub-title">
Predict House Prices using Machine Learning using Linear Regression
</div>
""", unsafe_allow_html=True)


st.markdown("""
### Predict House Prices using Machine Learning

Built with

✅ Streamlit

✅ Scikit-Learn

✅ Linear Regression

---
""")

# -----------------------------
# Dashboard
# -----------------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("🤖 Model", "Linear Regression")

with c2:
    st.metric("📁 Dataset", "USA Housing")

with c3:
    st.metric("📈 Records", "5000")

with c4:
    st.metric("🎯 Features", "5")

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("🏠 AI Predictor")

    st.markdown("### 🛠 Tech Stack")

    st.write("""
- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit
""")

    st.info("""
### 📊 Model
Linear Regression

### 📁 Dataset
USA Housing Dataset

### 👩‍💻 Developer
Habiba Siddique
""")

    st.success("Machine Learning Project")

# -----------------------------
# Load Model
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "house_price_model.pkl"

model = joblib.load(MODEL_PATH)

# -----------------------------
# Inputs
# -----------------------------
left, right = st.columns(2)

with left:

    income = st.number_input(
        "Average Area Income",
        value=60000.0
    )

    rooms = st.number_input(
        "Average Number of Rooms",
        value=7.0
    )

    population = st.number_input(
        "Area Population",
        value=30000.0
    )

with right:

    house_age = st.number_input(
        "Average House Age",
        value=5.0
    )

    bedrooms = st.number_input(
        "Average Number of Bedrooms",
        value=4.0
    )

st.write("")

# -----------------------------
# Prediction
# -----------------------------
if st.button("🚀 Predict House Price", use_container_width=True):

    prediction = model.predict([[
        income,
        house_age,
        rooms,
        bedrooms,
        population
    ]])

    st.balloons()

    st.markdown(
        f"""
        <div class="result-box">
        💰 Estimated House Price<br><br>
        ${prediction[0]:,.2f}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")
st.subheader("📊 Model Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("MAE", "80,879")

with col2:
    st.metric("RMSE", "100,444")

with col3:
    st.metric("R² Score", "91.80%")

st.markdown("---")

with st.expander("ℹ️ About this Project"):

    st.write("""
This project predicts house prices using a Machine Learning model trained on the USA Housing dataset.

### Technologies Used
- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit

### Machine Learning Algorithm
- Linear Regression

### Model Performance
- R² Score: 91.80%
- MAE: 80,879
- RMSE: 100,444
""")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.caption("""
Developed by **Habiba Siddique**

BS Computer Science Student

University of Agriculture Faisalabad

Machine Learning Project • 2026
""")