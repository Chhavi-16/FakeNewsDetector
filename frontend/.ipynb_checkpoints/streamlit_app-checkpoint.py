import streamlit as st
import time
import plotly.graph_objects as go
import numpy as np
# ---------------- PAGE STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "🏠 Home"

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="NewsGuard",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "theme" not in st.session_state:
    st.session_state.theme = "light"

if "predictions" not in st.session_state:
    st.session_state.predictions = []

# ---------------- THEME TOGGLE ----------------
def theme_toggle():
    st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"

# ---------------- CSS ----------------
def load_css(theme):
    if theme == "dark":
        bg = "#0e1117"
        text = "#94BBB6"
        card = "#222b36"
        accent = "#576063"

        st.markdown(f"""
    <style>
    .stApp {{
        background-color: #ffffff;
        color: {text};
        transition: all 0.5s ease;
    }}
    .title {{
        font-size: 60px;
        font-weight: bold;
        text-align: center;
        animation: fadeIn 2s;
    }}
    .subtitle {{
        text-align: center;
        font-size: 22px;
        margin-bottom: 20px;
    }}
    .card {{
        background-color: {card};
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        animation: float 3s ease-in-out infinite;
    }}
    @keyframes fadeIn {{
        from {{opacity: 0;}}
        to {{opacity: 1;}}
    }}
    @keyframes float {{
        0% {{transform: translateY(0px);}}
        50% {{transform: translateY(-10px);}}
        100% {{transform: translateY(0px);}}
    }}
    </style>
    """, unsafe_allow_html=True)
        
    else:
        bg = "#c1d5f3"
        text = "#080000"
        card = "#ffffff"
        accent = "#0c0e11"

    st.markdown(f"""
    <style>
    .stApp {{
        background-color: {bg};
        color: {text};
        transition: all 0.5s ease;
    }}
    /* Style Streamlit buttons in light (day) mode */
    .stButton > button {{
        background-color: #ffffff;
        color: {text};
        border: 1px solid rgba(0,0,0,0.08);
        padding: .45rem .9rem;
        border-radius: 8px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.06);
        transition: background-color 0.2s ease, transform 0.08s ease;
        cursor: pointer;
    }}
    .stButton > button:hover {{
        background-color: #000000;
        color: #ffffff;
        transform: translateY(-1px);
    }}
    /* Ensure text area and result card are white in day (light) mode */
    .stTextArea textarea,
    .stTextArea div[role="textbox"] {{
        background-color: #ffffff !important;
        color: {text} !important;
        border-radius: 8px;
        padding: .6rem;
        box-shadow: 0 6px 12px rgba(16,24,40,0.06);
        border: 1px solid rgba(0,0,0,0.06);
    }}
    .card {{
        background-color: {card};
        color: {text};
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.06);
        animation: float 3s ease-in-out infinite;
    }}
    .title {{
        font-size: 60px;
        font-weight: bold;
        text-align: center;
        animation: fadeIn 2s;
    }}
    .subtitle {{
        text-align: center;
        font-size: 22px;
        margin-bottom: 20px;
    }}
    .card {{
        background-color: {card};
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        animation: float 3s ease-in-out infinite;
    }}
    @keyframes fadeIn {{
        from {{opacity: 0;}}
        to {{opacity: 1;}}
    }}
    @keyframes float {{
        0% {{transform: translateY(0px);}}
        50% {{transform: translateY(-10px);}}
        100% {{transform: translateY(0px);}}
    }}
    </style>
    """, unsafe_allow_html=True)

load_css(st.session_state.theme)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🛡️ NewsGuard")

st.session_state.page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "🔍 Prediction", "📊 Analysis", "ℹ️ About"],
    index=["🏠 Home", "🔍 Prediction", "📊 Analysis", "ℹ️ About"].index(st.session_state.page)
)

st.sidebar.button("🌗 Toggle Day / Night", on_click=theme_toggle)

# ---------------- HOME PAGE ----------------
if st.session_state.page == "🏠 Home":

    st.markdown("<div class='title'>🛡️NewsGuard</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>AI-Powered Fake News Detection System</div>", unsafe_allow_html=True)

    st.markdown(
        "<div class='subtitle'>Verify the authenticity of news articles using Machine Learning and Deep Learning.</div>",
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- CARDS ----------
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
        <h3>🧠 AI Powered</h3>
        <p>Uses Machine Learning & Deep Learning models to analyze news credibility.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
        <h3>⚡ Real-Time Detection</h3>
        <p>Instantly classifies news as Real or Fake with confidence score.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
        <h3>📊 Visual Analysis</h3>
        <p>Interactive graphs explain prediction probabilities and model accuracy.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ---------- IMAGE ----------
    img_col1, img_col2, img_col3 = st.columns([1,2,1])
    with img_col2:
        st.image(
            "https://cdn-icons-png.flaticon.com/512/4712/4712035.png",
            caption="AI-powered News Verification",
            use_column_width=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- GO TO PREDICTION BUTTON ----------
    col_btn1, col_btn2, col_btn3 = st.columns([1,2,1])
    with col_btn2:
        if st.button("🚀 Go to Prediction"):
            st.session_state.page = "🔍 Prediction"
            st.rerun()


# ---------------- PREDICTION PAGE ----------------
elif st.session_state.page == "🔍 Prediction":
    st.title("📰 News Authenticity Checker")

    news_text = st.text_area(
        "Paste news headline or full article here",
        height=200
    )

    if st.button("Detect News 🛡️"):
        with st.spinner("Analyzing news with AI..."):
            time.sleep(2)

        # -------- DUMMY PREDICTION (Replace with ML Model) --------
        prediction = np.random.choice(["REAL", "FAKE"])
        confidence = round(np.random.uniform(85, 97), 2)

        color = "green" if prediction == "REAL" else "red"
        emoji = "🟢" if prediction == "REAL" else "🔴"

        st.markdown(
            f"""
            <div class='card'>
            <h2 style='color:{color}'>{emoji} {prediction} NEWS</h2>
            <h4>Prediction Confidence: {confidence}%</h4>
            </div>
            """,
            unsafe_allow_html=True
        )
        # store prediction history in session state
        st.session_state.predictions.append({"label": prediction, "confidence": confidence})
    col_btn1, col_btn2, col_btn3 = st.columns([1,2,1])
    with col_btn1:
        if st.button("🚀 Go to Analysis"):
            st.session_state.page = "📊 Analysis"
            st.rerun()

# ---------------- ANALYSIS PAGE ----------------
elif st.session_state.page == "📊 Analysis":
    st.title("📊 Model Analysis & Insights")

    col1, col2 = st.columns(2)

    # Prediction Probability
    with col1:
        preds = st.session_state.get("predictions", [])
        fake_count = sum(1 for p in preds if p.get("label") == "FAKE")
        real_count = sum(1 for p in preds if p.get("label") == "REAL")
        # fallback to sample values when no predictions have been made
        if fake_count + real_count == 0:
            fake_count, real_count = 30, 70

        fig = go.Figure(data=[
            go.Bar(
                x=["Fake", "Real"],
                y=[fake_count, real_count],
                marker_color=["red", "green"]
            )
        ])
        # ensure white background in light (day) mode
        if st.session_state.theme == "dark":
            paper_bg = "#0e1117"
            plot_bg = "#0e1117"
            font_color = "#ffffff"
            template = "plotly_dark"
        else:
            paper_bg = "#ffffff"
            plot_bg = "#ffffff"
            font_color = "#080000"
            template = "plotly"

        fig.update_layout(
            title="Prediction Probability",
            template=template,
            paper_bgcolor=paper_bg,
            plot_bgcolor=plot_bg,
            font=dict(color=font_color)
        )
        st.plotly_chart(fig, use_container_width=True)

    # Model Performance
    with col2:
        fig2 = go.Figure(data=[
            go.Bar(
                x=["Accuracy", "Precision", "Recall"],
                y=[92, 90, 88]
            )
        ])
        fig2.update_layout(title="Model Performance Metrics")
        st.plotly_chart(fig2, use_container_width=True)

    # Dataset Distribution
    fig3 = go.Figure(data=[
        go.Pie(
            labels=["Fake News", "Real News"],
            values=[4000, 6000],
            hole=0.4
        )
    ])
    fig3.update_layout(title="Dataset Distribution")
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("""
    ### 🧠 Model Explanation
    - Model Used: **BERT / LSTM (NLP-based)**
    - Dataset: Kaggle Fake News Dataset
    - Accuracy Achieved: **92%**
    """)

# ---------------- ABOUT PAGE ----------------
elif st.session_state.page == "ℹ️ About":
    st.title("ℹ️ About NewsGuard")

    st.markdown("""
    ### 🛡️ What is NewsGuard?
    NewsGuard is an AI-powered system designed to detect fake news using Natural Language Processing and Machine Learning.

    ### 🧠 Technology Used
    - Python
    - NLP
    - Machine Learning / Deep Learning
    - Streamlit
    - Plotly

    ### 👨‍💻 Project Details
    - Project Type: Minor / Major Project
    - Developed By: **Your Name**
    - Guide: **Faculty Name**
    - College: **College Name**

    ### 🔮 Future Scope
    - Multilingual news detection
    - Browser extension
    - Social media fake news verification
    - Image & video misinformation detection
    """)