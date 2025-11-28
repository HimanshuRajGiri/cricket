# app.py
import streamlit as st
import pickle
import pandas as pd
import os
import random


st.set_page_config(
    page_title="Cricket Score Predictor",
    page_icon="🏏",
    layout="wide"
)


background_images = [
   
    "./images/1.jpeg",
    "./images/2.jpeg",
    "./images/3.jpeg",
    "./images/4.jpeg",
    "./images/5.jpeg",
    "./images/6.jpeg",
    "./images/7.jpeg",
    "./images/8.jpeg",
    "./images/9.jpeg",
    "./images/10.jpeg",
    "./images/11.jpeg",
    "./images/12.jpeg",
    "./images/13.jpeg"
    
]

selected_bg = random.choice(background_images)


css_bg_path = selected_bg if selected_bg.startswith("http") else selected_bg



custom_css = f"""
<style>
/* Fonts */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Poppins', sans-serif;
    color: #e9f6ff;
}}

/* Background */
[data-testid="stAppViewContainer"] {{
    background-image: url("{css_bg_path}");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

/* Main glass container */
.block-container {{
    background: linear-gradient(180deg, rgba(8,10,20,0.55) 0%, rgba(5,6,12,0.55) 100%);
    border-radius: 16px;
    padding: 28px;
    backdrop-filter: blur(8px) saturate(120%);
    box-shadow: 0 8px 30px rgba(0,0,0,0.5);
    border: 1px solid rgba(255,255,255,0.04);
}}

/* Header */
.app-header {{
    text-align: center;
    font-size: 56px;
    font-weight: 800;
    color: #00e6ff;
    margin-top: 6px;
    margin-bottom: 4px;
    letter-spacing: 1px;
    text-shadow: 0 6px 18px rgba(0, 150, 255, 0.18);
}}

.app-subtitle {{
    text-align: center;
    color: #ffffff;
    font-size: 20px;
    margin-bottom: 18px;
    opacity: 0.95;
}}

/* Card style columns */
.card {{
    background: linear-gradient(135deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
    border-radius: 12px;
    padding: 16px;
    border: 1px solid rgba(255,255,255,0.03);
}}

/* Neon input/select styling */
div[role="listbox"], select {{
    background: rgba(0,0,0,0.55) !important;
    color: #ff3b3b !important;   /* red text */
    font-weight: 700 !important;
    border-radius: 10px !important;
    border: 2px solid rgba(255,59,59,0.18) !important;
    padding: 6px 10px !important;
    box-shadow: 0 6px 20px rgba(255,59,59,0.03) inset;
}}

/* style options in dropdowns (some browsers) */
option {{
    color: #ff3b3b !important;
    background: rgba(0,0,0,0.6) !important;
}}

/* Labels */
label {{
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
}}

/* Buttons */
.stButton>button {{
    background: linear-gradient(90deg, #00d0ff, #0077cc) !important;
    color: white !important;
    padding: 10px 24px !important;
    border-radius: 12px !important;
    border: none !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    box-shadow: 0 10px 30px rgba(0,120,200,0.14);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}}

.stButton>button:hover {{
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 16px 40px rgba(0,120,200,0.22);
}}

/* Success text style */
.stSuccess, .stSuccess p {{
    color: #b7ffdb !important;
    font-weight: 800;
}}

/* Footer (floating with spacing) */
.footer {{
    position: fixed;
    left: 0;
    bottom: -100px;
    width: 100%;
    text-align: center;
    padding: 14px 10px;
    background: linear-gradient(180deg, rgba(0,0,0,0.48), rgba(0,0,0,0.6));
    color: #e6f7ff;
    font-size: 15px;
    border-top: 1px solid rgba(0,230,255,0.06);
    backdrop-filter: blur(3px);
}}

/* safe space so content isn't hidden */
body::after {{
    content: "";
    display: block;
    height: 140px;
}}

/* responsive tweaks */
@media (max-width: 600px) {{
    .app-header {{
        font-size: 32px;
    }}
    .app-subtitle {{
        font-size: 15px;
    }}
}}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

st.markdown("<div class='app-header'>🏏 Cricket Score Predictor</div>", unsafe_allow_html=True)
st.markdown("<div class='app-subtitle'>Created by <b>Roushan Kumar</b> · Predict final score for T20 innings</div>", unsafe_allow_html=True)


st.sidebar.markdown("## 🧭 Navigation")
st.sidebar.markdown("---")
menu = st.sidebar.radio("", ["Predict Score", "About Project", "Model Info",  "Contact"])


model_path = "Model/model.pkl"
if not os.path.exists(model_path):
    st.sidebar.error("Model file not found at: Model/model.pkl")
    
    model_exists = False
    pipe = None
else:
    try:
        with open(model_path, "rb") as f:
            pipe = pickle.load(f)
        model_exists = True
    except Exception as ex:
        st.sidebar.error(f"Error loading model: {ex}")
        model_exists = False
        pipe = None


venues = [
    'Shere Bangla National Stadium', 'R Premadasa Stadium', 'Dubai International Cricket Stadium', 'New Wanderers Stadium', 'Eden Park', 'Newlands', 'Pallekele International Cricket Stadium', 'Kensington Oval, Bridgetown', 'Melbourne Cricket Ground', 'Beausejour Stadium, Gros Islet', 'Kennington Oval', 'Kingsmead', 'Westpac Stadium', 'Central Broward Regional Park Stadium Turf Ground', 'Seddon Park', 'SuperSport Park', 'Old Trafford', 'Zahur Ahmed Chowdhury Stadium', 'R.Premadasa Stadium, Khettarama', 'Sheikh Zayed Stadium', 'Sydney Cricket Ground', 'Trent Bridge', 'The Rose Bowl', 'Bay Oval', 'Wankhede Stadium', 'Eden Gardens', 'Gaddafi Stadium', 'Vidarbha Cricket Association Stadium, Jamtha', "Lord's", 'Adelaide Oval', 'M Chinnaswamy Stadium', 'Warner Park, Basseterre', 'Sophia Gardens', "Queen's Park Oval, Port of Spain", 'Brisbane Cricket Ground, Woolloongabba', 'Edgbaston', 'Mahinda Rajapaksa International Cricket Stadium, Sooriyawewa', 'Shere Bangla National Stadium, Mirpur', 'The Wanderers Stadium', 'Bharat Ratna Shri Atal Bihari Vajpayee Ekana Cricket Stadium', 'Feroz Shah Kotla', 'Punjab Cricket Association IS Bindra Stadium, Mohali', 'County Ground', 'National Stadium', 'Stadium Australia'
]


teams = [
    'Australia', 'New Zealand', 'South Africa', 'England', 'India',
    'West Indies', 'Pakistan', 'Bangladesh', 'Afghanistan', 'Sri Lanka'
]


if menu == "Predict Score":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Enter match details")
    col_left, col_right = st.columns([1, 1])

    with col_left:
        batting_team = st.selectbox("Batting Team", sorted(teams), index=sorted(teams).index("India") if "India" in teams else 0)
        bowling_team = st.selectbox("Bowling Team", sorted(teams), index=sorted(teams).index("Australia") if "Australia" in teams else 0)
        venue = st.selectbox("Venue", sorted(venues))

    with col_right:
        current_score = st.number_input("Current Score", min_value=0, step=1, value=80)
        overs = st.number_input("Overs Completed", min_value=0.0, max_value=20.0, step=0.1, value=10.0)
        wickets = st.number_input("Wickets Fallen", min_value=0, max_value=10, step=1, value=2)
        last_five = st.number_input("Runs in Last 5 Overs", min_value=0, step=1, value=40)

    st.markdown("</div>", unsafe_allow_html=True)
    st.write("")  # small gap

    if st.button("Predict Final Score 🎯"):
        # Basic validation
        if overs <= 0:
            st.error("Please enter overs greater than 0")
        else:
            balls_left = max(0, 120 - int(overs * 6))
            wickets_left = max(0, 10 - wickets)
            crr = current_score / overs if overs > 0 else 0.0

            input_df = pd.DataFrame({
                'batting_team': [batting_team],
                'bowling_team': [bowling_team],
                'venue': [venue],
                'current_score': [current_score],
                'ball_left': [balls_left],
                'wickets_left': [wickets_left],
                'current_run_rate': [crr],
                'last_five': [last_five],
                'wicket_left': [wickets_left]
            })

            if model_exists and pipe is not None:
                try:
                    pred = pipe.predict(input_df)
                    prediction = int(pred[0])
                    st.success(f"🏆 Predicted Final Score: **{prediction}** runs")
                    st.info(f"Current run rate: {crr:.2f} — Balls left: {balls_left} — Wickets left: {wickets_left}")
                except Exception as ex:
                    st.error(f"Error predicting: {ex}")
            else:
                st.warning("Model not available locally. Showing a simple heuristic estimate instead.")
                # simple heuristic: project CRR to remaining balls + last_five momentum
                projected = int(current_score + (crr * (120 - overs*6) / 6) + (last_five * 0.5))
                st.success(f"🏆 Heuristic Estimate: **{projected}** runs")
                st.info("Tip: place Model/model.pkl in project folder to enable real predictions.")


elif menu == "About Project":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📌 About This Project")
    st.write("""
**Cricket Score Predictor** is a modern web app that uses machine learning to predict
the final score of a T20 innings given the current match state.

**Highlights**
- Real-time inputs: current score, overs, wickets and recent form (last 5 overs)
- Venue-aware predictions (stadium has an impact)
- Designed for analysts, fantasy-league players and fans

**Use cases**
- Quick match outcome estimation
- Fantasy team decision support
- Broadcast augmentation and match visualization

**How to improve accuracy**
- Use richer historical data per venue & team
- Add ball-by-ball features (batter, bowler, over-by-over momentum)
- Incorporate weather and pitch reports
    """)
    st.markdown("</div>", unsafe_allow_html=True)


elif menu == "Model Info":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("⚙️ Model Information")

    st.write("""
### Architecture & Pipeline

**Preprocessing**
- Categorical features (teams, venues) → OneHotEncoding or Target encoding
- Numeric features normalized (if needed): current_score, current_run_rate, last_five

**Model Choices**
- RandomForestRegressor / XGBoost Regressor used in ensemble
- Grid-search / cross-validation for hyperparameter tuning

**Pipeline**
1. Column transformers for categorical & numeric columns  
2. Estimator (e.g., XGBoost / RandomForest)  
3. Calibration (if required)

**Evaluation**
- Typical metrics: MAE (mean absolute error), RMSE
- Expected MAE in good datasets: ~7–15 runs (depends on data volume & quality)

**How to retrain**
- Collect ball-by-ball historical T20 data
- Feature engineer per-venue trends, team-vs-team matchups
- Retrain pipeline and save as Model/model.pkl (pickle)
""")
    st.markdown("</div>", unsafe_allow_html=True)



elif menu == "Contact":
    st.header("✉️ Contact / Credits")
    st.write("""
- **Author**: Roushan Kumar  
- **GitHub**: https://github.com/ (Roushan Kumar)  
- **LinkedIn**: https://linkedin.com/ (Roushan Kumar)

If you'd like, send me your model pickle and I can show live predictions.
""")


footer_html = """
<div class='footer'>
    © 2025 <strong>Roushan Kumar</strong> 
    &nbsp;&nbsp;|&nbsp;&nbsp;
    <a href='https://github.com' target='_blank'>GitHub</a>&nbsp;&nbsp;|&nbsp;&nbsp;
    <a href='https://linkedin.com' target='_blank'>LinkedIn</a>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
