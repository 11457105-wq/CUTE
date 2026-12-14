import streamlit as st

st.set_page_config(
    page_title="語法點簡報提示詞生成器",
    page_icon="📘",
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
    .stSelectbox > div > div {
        background-color: #1e293b !important;
        color: #ffffff !important;
        border: 1px solid #64748b !important;
    }
    .stSelectbox [data-baseweb="select"] * {
        color: #ffffff !important;
    }
    .stMultiSelect > div > div {
        background-color: #1e293b !important;
        color: #ffffff !important;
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

st.title("📘 語法點簡報提示詞生成器")
st.markdown("輸入語法點，自動產生結構完整的簡報製作提示詞。")

with st.form("grammar_form"):
    grammar_point = st.text_input("語法點名稱", placeholder="例如：把字句、了（完成）、會 vs 能 vs 可以")
    
    col1, col2 = st.columns(2)
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A1 / TBCL 1-2", "TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5", "TOCFL C1+ / TBCL 6-7"]
        )
        focus = st.multiselect(
            "希望重點涵蓋",
            ["形式結構", "意義用法", "常見偏誤", "與相近語法比較", "真實情境例句", "練習活動建議"],
            default=["形式結構", "意義用法", "常見偏誤", "真實情境例句"]
        )
    with col2:
        comparison = st.text_input("想比較的相近語法（選填）", placeholder="例如：被字句、讓字句")
        style = st.selectbox("簡報風格", ["清楚實用（推薦）", "對比清楚", "情境導向", "練習密集"])
    
    extra_note = st.text_area("其他需求（選填）", placeholder="例如：希望多舉餐廳情境的例子、避免使用過難詞彙")
    
    submitted = st.form_submit_button("🚀 生成提示詞", use_container_width=True)

if submitted:
    if not grammar_point.strip():
        st.error("請輸入語法點名稱！")
    else:
        focus_str = "、".join(focus) if focus else "基本介紹"
        
        prompt = f"""你是一位專業的華語語法教學專家，請幫我設計一份針對「{grammar_point}」的教學簡報內容。

【基本資訊】
- 語法點：{grammar_point}
- 目標等級：{level}
- 重點涵蓋：{focus_str}
- 想比較的相近語法：{comparison if comparison else "無"}
- 簡報風格：{style}
- 其他需求：{extra_note if extra_note else "無"}

【請依序產出以下內容】

1. **語法點簡介**（用學習者能懂的語言說明這個語法在幹嘛）

2. **形式結構**
   - 基本句型公式
   - 各成分說明
   - 注意事項（否定、疑問、時態等）

3. **意義與用法**
   - 主要用法（分點說明）
   - 使用時機與限制

4. **真實情境例句**（至少 6 句，標註拼音，符合目標等級）

5. **常見偏誤與糾正**
   - 列出 3-5 個 L2 學習者常犯的錯誤
   - 正確說法 + 簡短解釋為什麼錯
"""
        if comparison:
            prompt += f"""
6. **與「{comparison}」的比較**
   - 相同點
   - 不同點
   - 什麼時候用哪個
"""
        prompt += """
7. **簡報分頁建議**
8. **課堂練習活動建議**（2-3 個）

請用繁體中文回答，內容要清楚、實用、符合學習者程度。"""

        st.success("✅ 提示詞已生成！")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞 (.txt)",
            data=prompt,
            file_name=f"{grammar_point}_語法簡報提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("建議搭配 Claude 或 GPT-4o 使用，產出品質較穩定。")
