import streamlit as st

st.set_page_config(
    page_title="生詞示意圖／影片提示詞生成器",
    page_icon="🎨",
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

st.title("🎨 生詞示意圖／影片提示詞生成器")
st.markdown("為生詞產生適合 AI 繪圖（Midjourney、DALL·E、Flux）或影片生成工具的提示詞。")

with st.form("image_form"):
    words = st.text_area(
        "生詞（每行一個或逗號分隔）",
        placeholder="例如：\n預約\n排隊\n結帳",
        height=120
    )
    
    col1, col2 = st.columns(2)
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A1 / TBCL 1-2", "TOCFL A2 / TBCL 3", "TOCFL B1 / TBCL 4", "TOCFL B2 / TBCL 5", "TOCFL C1+"]
        )
        style = st.selectbox(
            "圖片風格",
            ["清晰教學插圖（推薦）", "寫實照片風格", "可愛卡通", "簡約扁平設計", "手繪風格"]
        )
    with col2:
        scene = st.text_input("情境補充（選填）", placeholder="例如：餐廳、機場、教室")
        include_text = st.checkbox("希望圖片中出現中文生詞", value=False)
        for_video = st.checkbox("同時產生影片提示詞", value=False)
    
    submitted = st.form_submit_button("🎨 生成提示詞", use_container_width=True)

if submitted:
    if not words.strip():
        st.error("請至少輸入一個生詞！")
    else:
        word_list = [w.strip() for w in words.replace("，", ",").replace("\n", ",").split(",") if w.strip()]
        word_str = "、".join(word_list)
        
        prompt = f"""請為以下華語生詞設計適合 AI 繪圖的提示詞。

生詞：{word_str}
目標等級：{level}
圖片風格：{style}
情境：{scene if scene else "日常生活"}
是否要在圖片中顯示中文生詞：{"是" if include_text else "否"}

請針對每個生詞產出：
1. 英文繪圖提示詞（詳細描述畫面，適合 Midjourney / DALL·E / Flux）
2. 簡短中文說明這個圖要表達什麼
"""
        if for_video:
            prompt += "\n3. 同時提供適合 AI 影片生成工具的提示詞（描述動作與鏡頭）"
        
        prompt += "\n\n請用繁體中文回答說明部分，繪圖提示詞用英文。"

        st.success("✅ 提示詞已生成！")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞",
            data=prompt,
            file_name="生詞示意圖提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("建議使用 Midjourney、DALL·E 3 或 Flux 來生成圖片。")
