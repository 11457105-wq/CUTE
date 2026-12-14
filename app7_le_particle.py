import streamlit as st

st.set_page_config(
    page_title="「了」字用法診斷與練習",
    page_icon="✨",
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

st.title("✨ 「了」字用法診斷與練習")
st.markdown("診斷學習者「了」的常見偏誤，並自動產生針對性練習與清楚解釋。")

with st.form("le_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5", "TOCFL C1"]
        )
        focus = st.multiselect(
            "想練習的「了」用法",
            ["完成義（動詞後）", "變化義（句尾）", "即將發生", "了的省略", "常見偏誤診斷"],
            default=["完成義（動詞後）", "變化義（句尾）", "常見偏誤診斷"]
        )
    with col2:
        topic = st.text_input("練習主題（選填）", placeholder="例如：昨天的活動、天氣變化")
        num = st.selectbox("希望題數", ["6-8 題", "8-10 題", "10-12 題"])
    
    include_diag = st.checkbox("包含偏誤診斷說明", value=True)
    
    submitted = st.form_submit_button("✨ 生成練習", use_container_width=True)

if submitted:
    focus_str = "、".join(focus) if focus else "「了」的基本用法"
    
    prompt = f"""你是華語語法教學專家，請為 L2 學習者設計「了」字用法的練習與診斷材料。

【練習資訊】
- 目標等級：{level}
- 重點用法：{focus_str}
- 主題：{topic if topic else "日常生活"}
- 題數：{num}
- 是否包含偏誤診斷：{"是" if include_diag else "否"}

【請產出以下內容】
1. 「了」的核心用法簡要說明（符合該等級，避免過度理論）
2. 練習題（混合題型）：
   - 判斷句子中的「了」是哪種用法
   - 改錯題（常見偏誤）
   - 選擇正確位置放「了」
   - 完成句子
3. 每題附上正確答案
"""
    if include_diag:
        prompt += "4. 針對常見偏誤給出清楚解釋（為什麼錯、正確概念是什麼）\n"
    
    prompt += """
請特別針對學習者容易混淆的地方設計（例如：該不該用了、了的位置、完成 vs 變化）。
用繁體中文回答，內容要清楚、實用。"""

    st.success("✅ 練習提示詞已生成！")
    st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
    st.code(prompt, language=None)
    
    st.download_button(
        label="📥 下載提示詞",
        data=prompt,
        file_name="了字用法練習.txt",
        mime="text/plain"
    )

st.markdown("---")
st.caption("「了」是華語學習者最常見的痛點之一，建議反覆練習並搭配真實語境。")
