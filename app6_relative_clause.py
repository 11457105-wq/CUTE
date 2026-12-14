import streamlit as st

st.set_page_config(
    page_title="關係子句練習生成器",
    page_icon="🔗",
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

st.title("🔗 關係子句練習生成器")
st.markdown("針對 L2 學習者關係子句（的字結構）常見錯誤，自動產生分級練習與診斷題。")

with st.form("relative_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5", "TOCFL C1"]
        )
        focus = st.multiselect(
            "想練習的類型",
            ["主詞關係子句", "受詞關係子句", "的字省略", "複雜修飾", "常見偏誤診斷"],
            default=["主詞關係子句", "受詞關係子句", "常見偏誤診斷"]
        )
    with col2:
        topic = st.text_input("練習主題／情境（選填）", placeholder="例如：人物描述、物品、地方")
        num_questions = st.selectbox("希望題數", ["6-8 題", "8-10 題", "10-12 題"])
    
    include_explain = st.checkbox("每題附上簡短解釋", value=True)
    
    submitted = st.form_submit_button("🔗 生成練習", use_container_width=True)

if submitted:
    focus_str = "、".join(focus) if focus else "基本關係子句"
    
    prompt = f"""你是華語語法教學專家，請為 L2 學習者設計「關係子句（的字結構）」練習。

【練習資訊】
- 目標等級：{level}
- 練習類型：{focus_str}
- 主題／情境：{topic if topic else "日常生活"}
- 題數：{num_questions}
- 是否附解釋：{"是" if include_explain else "否"}

【請產出以下內容】
1. 簡短複習：關係子句的基本結構說明（符合該等級）
2. 練習題（包含以下題型混合）：
   - 選出正確的關係子句
   - 改錯題（常見偏誤）
   - 完成句子
   - 看圖或情境造句（如果適合）
3. 每題附上正確答案
"""
    if include_explain:
        prompt += "4. 每題附上簡短解釋（為什麼這樣用）\n"
    
    prompt += """
請特別針對 L2 學習者常見錯誤設計（例如：的的位置、語序、省略問題）。
用繁體中文回答，內容要清楚實用。"""

    st.success("✅ 練習提示詞已生成！")
    st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
    st.code(prompt, language=None)
    
    st.download_button(
        label="📥 下載提示詞",
        data=prompt,
        file_name="關係子句練習.txt",
        mime="text/plain"
    )

st.markdown("---")
st.caption("關係子句是中高級學習者常見痛點，建議搭配真實語料練習。")
