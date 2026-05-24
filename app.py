# pyrefly: ignore [missing-import]
import streamlit as st
# pyrefly: ignore [missing-import]
import joblib

model = joblib.load("logistic_regression_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.set_page_config(page_title="Spam Mail Checker", page_icon="🛡️", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
}

.stApp {
    background-color: #0a0a0f;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(99, 57, 255, 0.25), transparent),
        radial-gradient(ellipse 40% 30% at 80% 80%, rgba(255, 57, 130, 0.1), transparent);
}

.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 720px;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(99, 57, 255, 0.15);
    border: 1px solid rgba(99, 57, 255, 0.35);
    border-radius: 100px;
    padding: 6px 16px;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #a98bff;
    margin-bottom: 20px;
}

.hero-title {
    font-size: clamp(2.4rem, 6vw, 3.6rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.03em;
    color: #f0eeff;
    margin: 0 0 14px 0;
}

.hero-title span {
    background: linear-gradient(135deg, #6339ff 0%, #ff3982 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-sub {
    font-size: 1rem;
    font-weight: 400;
    color: #7a7a9a;
    margin-bottom: 40px;
    line-height: 1.6;
    font-family: 'DM Mono', monospace;
}

.card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 20px;
    padding: 32px;
    backdrop-filter: blur(12px);
}

.label-text {
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #5a5a7a;
    font-family: 'DM Mono', monospace;
    margin-bottom: 8px;
}

.stTextArea textarea {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 14px !important;
    color: #e0dff8 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.875rem !important;
    line-height: 1.7 !important;
    padding: 16px !important;
    transition: border-color 0.2s ease !important;
    resize: vertical !important;
}

.stTextArea textarea:focus {
    border-color: rgba(99, 57, 255, 0.6) !important;
    box-shadow: 0 0 0 3px rgba(99, 57, 255, 0.1) !important;
}

.stTextArea textarea::placeholder {
    color: #3a3a5a !important;
}

.stTextArea label {
    display: none !important;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #6339ff 0%, #8b5cf6 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 16px 32px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    margin-top: 16px !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(99, 57, 255, 0.45) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

.result-safe {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.12), rgba(16, 185, 129, 0.05));
    border: 1px solid rgba(16, 185, 129, 0.3);
    border-radius: 16px;
    padding: 24px 28px;
    margin-top: 24px;
    display: flex;
    align-items: center;
    gap: 16px;
}

.result-spam {
    background: linear-gradient(135deg, rgba(255, 57, 130, 0.12), rgba(255, 57, 130, 0.05));
    border: 1px solid rgba(255, 57, 130, 0.3);
    border-radius: 16px;
    padding: 24px 28px;
    margin-top: 24px;
    display: flex;
    align-items: center;
    gap: 16px;
}

.result-icon {
    font-size: 2.2rem;
    flex-shrink: 0;
}

.result-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-family: 'DM Mono', monospace;
    margin-bottom: 4px;
}

.result-label-safe { color: #34d399; }
.result-label-spam { color: #ff3982; }

.result-message {
    font-size: 1.15rem;
    font-weight: 700;
    letter-spacing: -0.01em;
}

.result-message-safe { color: #ecfdf5; }
.result-message-spam { color: #fff0f5; }

.warn-box {
    background: rgba(251, 191, 36, 0.08);
    border: 1px solid rgba(251, 191, 36, 0.25);
    border-radius: 12px;
    padding: 14px 20px;
    margin-top: 16px;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    color: #fbbf24;
    letter-spacing: 0.01em;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.07), transparent);
    margin: 28px 0;
}

.stats-row {
    display: flex;
    gap: 16px;
    margin-bottom: 28px;
}

.stat-chip {
    flex: 1;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 12px;
    padding: 14px 16px;
    text-align: center;
}

.stat-num {
    font-size: 1.4rem;
    font-weight: 800;
    color: #a98bff;
    letter-spacing: -0.02em;
}

.stat-desc {
    font-size: 0.68rem;
    color: #4a4a6a;
    font-family: 'DM Mono', monospace;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 2px;
}

.stAlert { display: none !important; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero-badge">🛡️ &nbsp; AI-Powered Detection</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Spam Mail<br><span>Checker</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Paste any email below — the model will instantly classify it.</p>', unsafe_allow_html=True)

st.markdown("""
<div class="stats-row">
    <div class="stat-chip">
        <div class="stat-num">ML</div>
        <div class="stat-desc">Logistic Model</div>
    </div>
    <div class="stat-chip">
        <div class="stat-num">TF-IDF</div>
        <div class="stat-desc">Vectorizer</div>
    </div>
    <div class="stat-chip">
        <div class="stat-num">~ms</div>
        <div class="stat-desc">Inference Time</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="label-text">✉ Email Content</div>', unsafe_allow_html=True)

email_text = st.text_area(
    "Email Text",
    placeholder="Type or paste the email content here…",
    height=180,
    label_visibility="collapsed"
)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

check = st.button("⚡  Analyse Email")

if check:
    if email_text.strip() == "":
        st.markdown('<div class="warn-box">⚠ &nbsp; Please enter some email text before analysing.</div>', unsafe_allow_html=True)
    else:
        email_features = vectorizer.transform([email_text])
        result = model.predict(email_features)

        if result[0] == 1:
            st.markdown("""
            <div class="result-safe">
                <div class="result-icon">✅</div>
                <div>
                    <div class="result-label result-label-safe">Verdict</div>
                    <div class="result-message result-message-safe">This email looks safe.</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-spam">
                <div class="result-icon">🚨</div>
                <div>
                    <div class="result-label result-label-spam">Verdict</div>
                    <div class="result-message result-message-spam">This email is spam.</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
