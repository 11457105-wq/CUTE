import streamlit as st

st.set_page_config(
    page_title="Information Gap 工作單生成器",
    page_icon="🔀",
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

st.title("🔀 Information Gap 工作單生成器")
st.markdown("根據主題與等級，自動產生資訊差活動工作單，促進真實溝通。")

with st.form("info_gap_form"):
    topic = st.text_input("活動主題", placeholder="例如：點餐、问路、自我介紹、週末計畫")
    
    col1, col2 = st.columns(2)
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A1 / TBCL 1-2", "TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5"]
        )
        pair_type = st.selectbox("活動形式", ["兩人一組（A/B 卡）", "三人一組", "找人問答（Find Someone Who）"])
    with col2:
        time = st.selectbox("預計時間", ["10-15 分鐘", "15-20 分鐘", "20-30 分鐘"])
        focus = st.multiselect(
            "想練習的重點",
            ["生詞運用", "特定語法", "問句練習", "描述能力", "比較能力"],
            default=["生詞運用", "問句練習"]
        )
    
    extra = st.text_area("其他要求（選填）", placeholder="例如：希望結合餐廳生詞、需要提供答案卡")
    
    submitted = st.form_submit_button("🚀 生成工作單提示詞", use_container_width=True)

if submitted:
    if not topic.strip():
        st.error("請輸入活動主題！")
    else:
        focus_str = "、".join(focus) if focus else "一般溝通"
        
        prompt = f"""你是華語教學活動設計專家，請幫我設計一個 Information Gap（資訊差）活動。

【活動資訊】
- 主題：{topic}
- 目標等級：{level}
- 活動形式：{pair_type}
- 預計時間：{time}
- 練習重點：{focus_str}
- 其他要求：{extra if extra else "無"}

【請產出以下內容】
1. 活動目標
2. 所需準備（印製材料、時間分配）
3. 完整的 A 卡內容
4. 完整的 B 卡內容
5. 學生需要互相詢問的問題示例
6. 活動進行步驟（教師說明用）
7. 可能的延伸活動

請用繁體中文回答，內容要清楚、可直接列印使用。"""

        st.success("✅ 工作單提示詞已生成！")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞",
            data=prompt,
            file_name=f"{topic}_InfoGap工作單.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("Information Gap 活動能有效提升學生真實溝通能力。")
