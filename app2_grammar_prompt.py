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
    }
    h1 {
        color: #38bdf8 !important;
    }
    .stMarkdown, .stMarkdown p, label {
        color: #e2e8f0 !important;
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
    
    extra_note = st.text_area("其他需求（選填）", placeholder="例如：希望多舉餐廳情境的例子")
    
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
1. 語法點簡介
2. 形式結構
3. 意義與用法
4. 真實情境例句（至少6句，標註拼音）
5. 常見偏誤與糾正
"""
        if comparison:
            prompt += f"6. 與「{comparison}」的比較\n"
        prompt += """7. 簡報分頁建議
8. 課堂練習活動建議

請用繁體中文回答，內容要清楚、實用。"""

        st.success("✅ 提示詞已生成！")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞",
            data=prompt,
            file_name=f"{grammar_point}_語法簡報提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("建議搭配 Claude 或 GPT-4o 使用。")
