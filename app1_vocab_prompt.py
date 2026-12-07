import streamlit as st

st.set_page_config(
    page_title="生詞簡報提示詞生成器",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom dark theme CSS - improved contrast
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0a0e17 0%, #111827 100%);
        color: #e2e8f0;
    }
    h1, h2, h3 {
        color: #00d4ff !important;
    }
    label, .stMarkdown, p, span, div {
        color: #e2e8f0 !important;
    }
    .stTextInput > div > div > input, 
    .stTextArea > div > div > textarea {
        background-color: #1e293b !important;
        color: #f1f5f9 !important;
        border: 1px solid #475569 !important;
    }
    .stSelectbox > div > div {
        background-color: #1e293b !important;
        color: #f1f5f9 !important;
    }
    .stCheckbox label {
        color: #e2e8f0 !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff, #7c3aed) !important;
        color: white !important;
        border: none !important;
        font-weight: 600 !important;
    }
    .stButton > button:hover {
        opacity: 0.9;
    }
    .output-box {
        background: #1e293b;
        border: 1px solid #00d4ff66;
        border-radius: 12px;
        padding: 1.25rem;
        margin-top: 1rem;
        white-space: pre-wrap;
        font-family: 'Noto Sans TC', monospace;
        line-height: 1.7;
        color: #f1f5f9;
    }
    .stCaption, small {
        color: #94a3b8 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("📝 生詞簡報提示詞生成器")
st.markdown("輸入生詞與教學資訊，一鍵產出可直接貼給 AI 的優化提示詞，快速製作生詞簡報。")
