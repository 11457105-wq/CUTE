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
        image_style = st.selectbox(
            "圖像風格",
            ["清楚教學插畫（推薦）", "真實照片風格", "扁平向量風格", "可愛卡通風格", "水墨中國風", "3D 渲染"]
        )
        aspect = st.selectbox("畫面比例", ["正方形 1:1", "橫式 16:9", "直式 9:16", "簡報用 4:3"])
    with col2:
        include_text = st.checkbox("希望圖中包含中文生詞", value=False)
        include_pinyin = st.checkbox("希望圖中包含拼音", value=False)
        cultural = st.checkbox("加入台灣／華人文化元素", value=True)
        tool = st.selectbox(
            "目標工具",
            ["通用（適用大多數 AI 繪圖）", "Midjourney", "DALL·E 3", "Flux / SDXL", "影片生成（Runway / Kling）"]
        )
    
    context = st.text_input("情境補充（選填）", placeholder="例如：在台灣夜市、在捷運站、在咖啡廳")
    
    submitted = st.form_submit_button("🚀 生成提示詞", use_container_width=True)

if submitted:
    if not words.strip():
        st.error("請至少輸入一個生詞！")
    else:
        word_list = [w.strip() for w in words.replace("，", ",").replace("\n", ",").split(",") if w.strip()]
        
        st.success(f"✅ 已為 {len(word_list)} 個生詞生成提示詞")
        
        for i, word in enumerate(word_list, 1):
            # Build English prompt base
            style_map = {
                "清楚教學插畫（推薦）": "clean educational illustration, simple and clear, soft colors, white background",
                "真實照片風格": "realistic photograph, natural lighting, authentic scene",
                "扁平向量風格": "flat vector illustration, minimal design, bold colors",
                "可愛卡通風格": "cute cartoon style, kawaii, friendly characters",
                "水墨中國風": "Chinese ink wash painting style, traditional, elegant brush strokes",
                "3D 渲染": "3D rendered, soft lighting, high quality"
            }
            
            prompt_en = f"{style_map.get(image_style, 'clean illustration')}, depicting the concept of Chinese word '{word}'"
            
            if context:
                prompt_en += f", in the context of {context}"
            if cultural:
                prompt_en += ", with Taiwanese or Chinese cultural elements"
            if include_text:
                prompt_en += f", include the Chinese characters '{word}' clearly in the image"
            if include_pinyin:
                prompt_en += ", include pinyin below the characters"
            
            prompt_en += ", high quality, suitable for language teaching materials --ar "
            ar_map = {"正方形 1:1": "1:1", "橫式 16:9": "16:9", "直式 9:16": "9:16", "簡報用 4:3": "4:3"}
            prompt_en += ar_map.get(aspect, "1:1")
            
            if tool == "Midjourney":
                prompt_en += " --v 6 --stylize 100"
            elif tool == "影片生成（Runway / Kling）":
                prompt_en = f"A short educational video clip showing the concept of '{word}'" + (f" in {context}" if context else "") + ", clear and simple, suitable for Chinese language learners, smooth motion"
            
            # Chinese explanation prompt
            zh_prompt = f"""請幫我為華語生詞「{word}」設計一個教學用示意圖的 AI 繪圖提示詞。

要求：
- 風格：{image_style}
- 比例：{aspect}
- 情境：{context if context else "一般日常"}
- 是否包含中文字：{"是" if include_text else "否"}
- 是否包含拼音：{"是" if include_pinyin else "否"}
- 文化元素：{"加入台灣／華人文化元素" if cultural else "無特別要求"}

請產出：
1. 英文繪圖提示詞（可直接複製使用）
2. 中文說明這個圖應該呈現什麼內容
3. 適合用在教學的哪個環節"""

            with st.expander(f"【{i}】{word}", expanded=True):
                st.markdown("**英文提示詞（可直接複製）：**")
                st.code(prompt_en, language=None)
                st.markdown("**進階中文提示詞（給 AI 再優化）：**")
                st.code(zh_prompt, language=None)
        
        st.download_button(
            label="📥 下載全部提示詞",
            data="\n\n".join([f"=== {w} ===\n{style_map.get(image_style)}\n" for w in word_list]),
            file_name="生詞圖像提示詞.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("提示：Midjourney 建議加上 --v 6；DALL·E 直接貼英文提示詞即可。")
