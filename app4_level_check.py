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

st.title("📊 教材等級比對工具")
st.markdown("快速查詢詞彙或語法點對應的 TBCL / TOCFL 等級，並提供教學建議。")

with st.form("level_form"):
    content = st.text_area(
        "請輸入要查詢的詞彙或語法點（可一次多個，用逗號或換行分隔）",
        placeholder="例如：\n預約\n把字句\n雖然...但是...",
        height=150
    )
    
    col1, col2 = st.columns(2)
    with col1:
        query_type = st.selectbox("查詢類型", ["詞彙", "語法點", "混合"])
    with col2:
        need_example = st.checkbox("同時提供簡單例句", value=True)
    
    submitted = st.form_submit_button("🔍 開始查詢", use_container_width=True)

if submitted:
    if not content.strip():
        st.error("請輸入要查詢的內容！")
    else:
        items = [w.strip() for w in content.replace("，", ",").replace("\n", ",").split(",") if w.strip()]
        items_str = "、".join(items)
        
        prompt = f"""你是華語教學與語言等級專家，請幫我查詢以下內容的等級資訊。

查詢內容：{items_str}
查詢類型：{query_type}

請針對每一項提供：
1. 預估的 TOCFL 等級
2. 預估的 TBCL 等級
3. 簡短說明為什麼是這個等級
"""
        if need_example:
            prompt += "4. 一個符合該等級的簡單例句（標註拼音）\n"
        
        prompt += """
最後請總結：
- 這些內容整體適合哪個程度的學習者
- 教學時需要注意的地方

請用繁體中文清楚回答。"""

        st.success("✅ 查詢提示詞已生成！請複製到 AI 使用。")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞",
            data=prompt,
            file_name="等級比對提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("參考資源：國家華語測驗推動工作委員會（TOCFL）、華語文能力分級基準（TBCL）")
