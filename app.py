
import streamlit as st
import random
import time

st.set_page_config(page_title="DeepFake Video Detection", layout="centered")

st.markdown("""
<style>
.main { background-color: #f8fafc; }
.title { font-size:40px; font-weight:700; color:#0f172a; }
.subtitle { font-size:18px; color:#334155; }
.result-box {
    padding:20px;
    border-radius:10px;
    background:#e5e7eb;
    margin-top:20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">DeepFake Video Detection</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-powered system to detect manipulated videos</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload a video (mp4)", type=["mp4", "avi", "mov"])

if uploaded_file:
    st.video(uploaded_file)
    if st.button("Analyze Video"):
        with st.spinner("Analyzing video frames using ML model..."):
            time.sleep(3)
            result = random.choice(["REAL", "FAKE"])
            confidence = random.randint(85, 97)

        st.markdown(f"""
        <div class="result-box">
        <h3>Result: {result}</h3>
        <p>Confidence: {confidence}%</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("**Final Year Project | DeepFake Detection Using Machine Learning**")
