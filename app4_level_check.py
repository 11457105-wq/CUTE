import streamlit as st

st.set_page_config(
    page_title="教材等級比對工具",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0a0e17 0%, #111827 100%);
        color: #e2e8f0;
    }
    h1, h2, h3 { color: #00d4ff !important; }
    .stTextInput > div > div > input {
        background-color: #1a2332; color: #e2e8f0; border: 1px solid #1e293b;
    }
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff, #7c3aed);
        color: white; border: none; font-weight: 600;
    }
    .resource-card {
        background: #1a2332;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1rem;
    }
    .resource-card a {
        color: #00d4ff;
        text-decoration: none;
        font-weight: 500;
    }
    .resource-card a:hover {
        text-decoration: underline;
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 教材等級比對工具")
st.markdown("快速查詢詞彙／語法對應等級，並連結官方資源。")

st.subheader("官方資源快速連結")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="resource-card">
        <h4>🇹🇼 國教院 TBCL</h4>
        <p>臺灣華語文能力基準</p>
        <a href="https://coct.naer.edu.tw/" target="_blank">進入國教院華語文語料庫與能力基準整合應用系統 →</a><br><br>
        <a href="https://www.naer.edu.tw/" target="_blank">國家教育研究院官網 →</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="resource-card">
        <h4>📝 TOCFL 華語文能力測驗</h4>
        <p>官方等級與詞彙表</p>
        <a href="https://tocfl.edu.tw/" target="_blank">TOCFL 官方網站 →</a><br><br>
        <a href="https://tocfl.edu.tw/index.php/exam/download" target="_blank">下載詞彙表與語法表 →</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.subheader("簡易等級對照參考")

st.markdown("""
| TOCFL | TBCL | CEFR | 大致程度 |
|-------|------|------|----------|
| 入門級 | 1-2 級 | A1 | 能處理最基本日常需求 |
| 基礎級 | 3 級 | A2 | 能進行簡單社交與生活溝通 |
| 進階級 | 4 級 | B1 | 能處理一般工作與旅行情境 |
| 高階級 | 5 級 | B2 | 能討論較抽象話題 |
| 流利級 | 6-7 級 | C1 | 接近母語者程度 |
""")

st.markdown("---")
st.subheader("詞彙／語法等級查詢提示詞")

query = st.text_input("輸入想查詢的詞彙或語法點", placeholder="例如：預約、把字句、了")

if st.button("產生查詢提示詞", use_container_width=True):
    if query.strip():
        prompt = f"""請幫我查詢華語「{query}」在以下標準中的等級定位：

1. 臺灣華語文能力基準（TBCL）大約落在幾級？
2. TOCFL 華語文能力測驗大約對應哪個等級？
3. 這個詞／語法通常在什麼階段教？
4. 有哪些相近或容易混淆的詞／語法？
5. 給 3 個符合該等級的自然例句（附拼音）。

請用繁體中文回答，並盡量參考官方標準。"""
        
        st.success("提示詞已生成，可複製到 AI 使用：")
        st.code(prompt, language=None)
        st.download_button("📥 下載", data=prompt, file_name=f"{query}_等級查詢.txt", mime="text/plain")
    else:
        st.warning("請輸入想查詢的內容")

st.markdown("---")
st.caption("建議教師備課時優先參考國教院 TBCL 與 TOCFL 官方詞彙／語法表。")
