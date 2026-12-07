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
        background: rgba(124, 58, 237, 0.2);
        border-left: 3px solid #7c3aed;
        padding: 0.75rem 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔗 關係子句練習生成器")
st.markdown("針對 L2 華語學習者「的」字關係子句常見痛點，自動產生分級練習與診斷題。")

st.markdown("""
<div class="highlight">
<strong>為什麼做這個工具？</strong><br>
關係子句（的字結構）是華語 L2 學習者最常見、最容易出錯的語法之一。
母語為英文的學習者常受「關係代名詞」干擾，母語為日韓的學習者則常在「的」的位置與省略上出錯。
本工具專為解決這些真實痛點設計。
</div>
""", unsafe_allow_html=True)

with st.form("rc_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A2（初級後半）", "TOCFL B1（中級）", "TOCFL B2（中高級）"]
        )
        focus = st.selectbox(
            "練習重點",
            ["基本「的」字結構（人／物）", "時間／地點關係子句", "較複雜的多層關係子句", "「的」的省略時機", "綜合診斷與改錯"]
        )
    with col2:
        num_items = st.slider("希望生成幾題", 5, 15, 8)
        include_explain = st.checkbox("每題附上簡短解釋", value=True)
        include_answer = st.checkbox("附上參考答案", value=True)
    
    theme = st.text_input("主題／情境（選填）", placeholder="例如：介紹朋友、描述家鄉、談論興趣")
    common_error = st.multiselect(
        "特別針對哪些常見錯誤",
        ["關係子句位置錯誤", "多餘的「的」", "缺少「的」", "關係代名詞殘留（who/which）", "主語與關係子句混淆"],
        default=["關係子句位置錯誤", "多餘的「的」", "缺少「的」"]
    )
    
    submitted = st.form_submit_button("🚀 生成練習題提示詞", use_container_width=True)

if submitted:
    error_str = "、".join(common_error) if common_error else "一般常見錯誤"
    
    prompt = f"""你是一位專精華語二語習得的語法教學專家，特別了解 L2 學習者在「關係子句（的字結構）」上的偏誤類型。

請幫我設計一套針對「關係子句」的練習題。

【基本資訊】
- 目標等級：{level}
- 練習重點：{focus}
- 題數：約 {num_items} 題
- 主題／情境：{theme if theme else "一般日常"}
- 特別針對的常見錯誤：{error_str}
- 是否附解釋：{"是" if include_explain else "否"}
- 是否附答案：{"是" if include_answer else "否"}

【請產出以下完整內容】

1. **簡短教學重點提醒**（給教師看，3-5 點，點出這個等級最容易出的問題）

2. **練習題**（請嚴格控制語言難度在目標等級內）

   題型建議混合：
   - 看圖／情境選正確的關係子句
   - 把兩個簡單句合併成關係子句
   - 改錯題（特別針對上面列出的常見錯誤）
   - 完成句子
   - 翻譯（英翻中或中翻中，視等級）

3. **每題都請標註**：
   - 題號
   - 題目
   - （若勾選）簡短解釋為什麼這樣答
   - （若勾選）參考答案

4. **最後給教師的使用建議**
   - 這套題適合用在哪個教學環節
   - 如何做課堂回饋

請用繁體中文回答，內容要專業、實用、可直接拿進教室使用。"""

    st.success("✅ 提示詞已生成！")
    st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
    st.code(prompt, language=None)
    
    st.download_button(
        label="📥 下載提示詞",
        data=prompt,
        file_name="關係子句練習生成提示詞.txt",
        mime="text/plain"
    )

st.markdown("---")
st.caption("這個工具直接對應 L2 華語學習者真實痛點，是決賽展示時很有說服力的自創工具。")
