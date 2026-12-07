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
        background: linear-gradient(180deg, #0a0e17 0%, #111827 100%);
        color: #e2e8f0;
    }
    h1, h2, h3 { color: #00d4ff !important; }
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background-color: #1a2332; color: #e2e8f0; border: 1px solid #1e293b;
    }
    .stSelectbox > div > div { background-color: #1a2332; color: #e2e8f0; }
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff, #7c3aed);
        color: white; border: none; font-weight: 600;
    }
    .output-box {
        background: #1a2332; border: 1px solid #00d4ff33;
        border-radius: 12px; padding: 1.25rem; margin-top: 1rem;
        white-space: pre-wrap; line-height: 1.7;
    }
    .highlight {
        background: rgba(0, 212, 255, 0.1);
        border-left: 3px solid #00d4ff;
        padding: 0.75rem 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
</style>
""", unsafe_allow_html=True)

st.title("✨ 「了」字用法診斷與練習生成器")
st.markdown("診斷學習者「了」的常見偏誤，並自動產生針對性練習與清楚解釋。")

st.markdown("""
<div class="highlight">
<strong>為什麼「了」是痛點？</strong><br>
「了」是華語最難掌握的語法點之一。它有完成體、變化、語氣等多種用法，
L2 學習者常出現「該用不用、不該用卻用、位置錯誤」等問題。
本工具專為幫助教師快速產出針對性練習而設計。
</div>
""", unsafe_allow_html=True)

with st.form("le_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A2（剛學「了」）", "TOCFL B1（開始混用）", "TOCFL B2（細緻區分）"]
        )
        focus = st.selectbox(
            "本次重點",
            ["動詞後的「了」（完成）", "句尾「了」（變化／新情況）", "「了」的位置", "該不該用「了」", "「了」與「過」的區分", "綜合診斷"]
        )
    with col2:
        num_items = st.slider("希望生成幾題", 6, 15, 8)
        include_diag = st.checkbox("包含診斷說明（為什麼錯）", value=True)
        include_contrast = st.checkbox("包含正誤對比", value=True)
    
    learner_errors = st.multiselect(
        "特別想針對的學習者錯誤類型",
        [
            "該用「了」卻沒用",
            "不該用「了」卻用了",
            "「了」放錯位置",
            "「了」與「過」混淆",
            "句尾「了」與動詞後「了」分不清",
            "在否定句／疑問句中誤用「了」"
        ],
        default=["該用「了」卻沒用", "不該用「了」卻用了", "「了」放錯位置"]
    )
    
    theme = st.text_input("希望練習的情境（選填）", placeholder="例如：描述昨天做的事、說明變化、講故事")
    
    submitted = st.form_submit_button("🚀 生成診斷練習提示詞", use_container_width=True)

if submitted:
    error_str = "、".join(learner_errors) if learner_errors else "一般常見錯誤"
    
    prompt = f"""你是一位專精華語體貌系統與二語習得的專家，特別了解 L2 學習者在「了」字使用上的偏誤。

請幫我設計一套針對「了」的診斷與練習材料。

【基本資訊】
- 目標等級：{level}
- 本次重點：{focus}
- 題數：約 {num_items} 題
- 特別針對的錯誤類型：{error_str}
- 情境：{theme if theme else "一般日常與敘事"}
- 是否包含診斷說明：{"是" if include_diag else "否"}
- 是否包含正誤對比：{"是" if include_contrast else "否"}

【請產出以下完整內容】

1. **給教師的快速重點提醒**
   - 這個等級的學習者最常在「了」上犯哪些錯？
   - 教學時最需要強調的 3 個點

2. **診斷練習題**（混合題型）
   - 判斷正誤 + 改錯
   - 選擇正確位置放「了」
   - 完成句子（決定要不要加「了」）
   - 情境判斷（這句話該不該用「了」）
   - 正誤對比選擇

3. **每題都請包含**：
   - 清楚的題目
   - 參考答案
   - （若勾選）為什麼對／為什麼錯的簡短說明（用學習者能懂的話）
   - （若勾選）正誤對比示範

4. **總結：什麼時候一定要用「了」？什麼時候絕對不要用？**
   - 用條列或表格清楚呈現

5. **教師課堂使用建議**
   - 建議怎麼帶這套練習
   - 如何做有效回饋

請用繁體中文回答，解釋要清楚、避免過度理論化，以實用為主。"""

    st.success("✅ 提示詞已生成！")
    st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
    st.code(prompt, language=None)
    
    st.download_button(
        label="📥 下載提示詞",
        data=prompt,
        file_name="了字用法診斷練習提示詞.txt",
        mime="text/plain"
    )

st.markdown("---")
st.caption("「了」是華語教學公認的難點，這個自創工具能直接展現你對學習者痛點的理解。")
