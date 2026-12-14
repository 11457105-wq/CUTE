import streamlit as st

st.set_page_config(
    page_title="生詞簡報提示詞生成器",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }
    h1, h2, h3 {
        color: #38bdf8 !important;
    }
    p, label, span, div, .stMarkdown {
        color: #f1f5f9 !important;
    }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #1e293b !important;
        color: #ffffff !important;
        border: 1px solid #64748b !important;
    }
    
    /* 下拉選單本體（選中後顯示的字 → 白色） */
    .stSelectbox > div > div {
        background-color: #1e293b !important;
        color: #ffffff !important;
        border: 1px solid #64748b !important;
    }
    .stSelectbox [data-baseweb="select"] {
        background-color: #1e293b !important;
        color: #ffffff !important;
    }
    .stSelectbox [data-baseweb="select"] span {
        color: #ffffff !important;
    }
    
    /* 下拉展開後的選項列表 → 淺底 + 深黑字 */
    div[data-baseweb="popover"] {
        background-color: #f8fafc !important;
        border: 1px solid #cbd5e1 !important;
    }
    div[data-baseweb="popover"] ul {
        background-color: #f8fafc !important;
    }
    div[data-baseweb="popover"] li {
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }
    div[data-baseweb="popover"] li span {
        color: #0f172a !important;
    }
    div[data-baseweb="popover"] li:hover {
        background-color: #e2e8f0 !important;
    }
    
    .stCheckbox label {
        color: #f1f5f9 !important;
    }
    .stButton > button {
        background: linear-gradient(90deg, #0ea5e9, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
    }
    .output-box {
        background-color: #1e293b;
        border: 1px solid #38bdf8;
        border-radius: 10px;
        padding: 1.2rem;
        margin-top: 1rem;
        white-space: pre-wrap;
        line-height: 1.7;
        color: #f8fafc;
    }
    .stCaption {
        color: #94a3b8 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("📝 生詞簡報提示詞生成器")
st.markdown("輸入生詞與教學資訊，一鍵產出可直接貼給 AI 的優化提示詞，快速製作生詞簡報。")

with st.form("vocab_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        words = st.text_area(
            "生詞列表（每行一個，或用逗號分隔）",
            placeholder="例如：\n預約\n取消\n遲到\n準時",
            height=150
        )
        level = st.selectbox(
            "目標等級",
            ["TOCFL A1 / TBCL 1-2", "TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5", "TOCFL C1+ / TBCL 6-7"]
        )
    
    with col2:
        theme = st.text_input("主題／情境（選填）", placeholder="例如：餐廳訂位、機場報到")
        include_example = st.checkbox("包含例句", value=True)
        include_collocation = st.checkbox("包含常見搭配", value=True)
        include_practice = st.checkbox("包含簡單練習建議", value=True)
        style = st.selectbox(
            "簡報風格偏好",
            ["清楚實用（推薦）", "活潑有趣", "專業正式", "視覺導向"]
        )
    
    submitted = st.form_submit_button("🚀 生成提示詞", use_container_width=True)

if submitted:
    if not words.strip():
        st.error("請至少輸入一個生詞！")
    else:
        word_list = [w.strip() for w in words.replace("，", ",").replace("\n", ",").split(",") if w.strip()]
        word_str = "、".join(word_list)
        
        prompt = f"""你是一位經驗豐富的華語教師，請幫我設計一份「生詞教學簡報」的完整內容。

【基本資訊】
- 生詞：{word_str}
- 目標等級：{level}
- 主題／情境：{theme if theme else "一般日常"}
- 簡報風格：{style}

【請產出以下內容】
1. 每個生詞的：
   - 注音（漢語拼音 + 聲調）
   - 詞性
   - 簡單中文解釋（符合該等級）
   - 英文對照（簡短）
"""
        if include_example:
            prompt += "   - 2-3 個自然、實用的例句（標註拼音）\n"
        if include_collocation:
            prompt += "   - 常見搭配詞組（2-3 個）\n"
        
        prompt += """
2. 整體建議的簡報結構（分頁建議）
3. 視覺呈現建議（顏色、圖示、版面）
"""
        if include_practice:
            prompt += "4. 2-3 個快速練習活動建議（適合課堂使用）\n"
        
        prompt += """
請用繁體中文回答，內容要實用、符合學習者程度，避免過難詞彙。直接給出可複製使用的內容。"""

        st.success("✅ 提示詞已生成！請複製下方內容，貼到 ChatGPT / Claude / Gemini 等 AI 使用。")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞 (.txt)",
            data=prompt,
            file_name="生詞簡報提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("提示：生成後可直接複製到任何大型語言模型使用。建議搭配「請用繁體中文回答」效果更佳。")
