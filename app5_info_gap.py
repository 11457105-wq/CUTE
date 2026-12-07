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

st.title("🔀 Information Gap 工作單生成器")
st.markdown("根據主題與等級，自動產生資訊差活動，促進真實溝通。")

with st.form("infogap_form"):
    theme = st.text_input("活動主題", placeholder="例如：訂餐廳、找路、介紹家人、討論週末計畫")
    
    col1, col2 = st.columns(2)
    with col1:
        level = st.selectbox(
            "目標等級",
            ["TOCFL A1 / 初級", "TOCFL A2", "TOCFL B1", "TOCFL B2 以上"]
        )
        activity_type = st.selectbox(
            "活動類型",
            ["A/B 兩人資訊差（經典）", "找出不同處", "完成表格／時間表", "解決問題（共同決策）", "角色扮演資訊差"]
        )
    with col2:
        pair_or_group = st.selectbox("分組方式", ["兩人一組", "三人小組", "四人小組"])
        time_needed = st.selectbox("預計時間", ["10-15 分鐘", "15-20 分鐘", "20-30 分鐘"])
    
    target_lang = st.multiselect(
        "希望練習的語言點（選填）",
        ["詢問資訊", "描述外貌／物品", "表達喜好", "詢問與回答時間地點", "比較", "提出建議", "確認與澄清"],
        default=["詢問資訊", "確認與澄清"]
    )
    
    extra = st.text_area("其他要求（選填）", placeholder="例如：希望加入台灣夜市元素、需要準備圖卡")
    
    submitted = st.form_submit_button("🚀 生成工作單提示詞", use_container_width=True)

if submitted:
    if not theme.strip():
        st.error("請輸入活動主題！")
    else:
        lang_str = "、".join(target_lang) if target_lang else "一般溝通"
        
        prompt = f"""你是一位專業的華語教學活動設計專家，請幫我設計一個 Information Gap（資訊差）活動。

【活動基本資訊】
- 主題：{theme}
- 目標等級：{level}
- 活動類型：{activity_type}
- 分組方式：{pair_or_group}
- 預計時間：{time_needed}
- 希望練習的語言點：{lang_str}
- 其他要求：{extra if extra else "無"}

【請產出完整活動設計，包含以下內容】

1. **活動名稱**（吸引人又清楚）

2. **活動目標**
   - 語言目標
   - 溝通目標

3. **所需準備**
   - 教師需要準備什麼
   - 學生需要什麼

4. **A 卡內容**（完整可直接印給學生 A 的資訊）
   - 用表格或清楚條列
   - 符合目標等級的語言

5. **B 卡內容**（完整可直接印給學生 B 的資訊）
   - 與 A 卡形成資訊差
   - 同樣符合等級

6. **活動流程**（分步驟說明教師怎麼操作）
   - 準備階段
   - 進行階段
   - 結束與回饋階段

7. **可能出現的語言範例**
   - 學生可能會用到的句子（給教師參考）

8. **延伸變化建議**（1-2 個）

請用繁體中文回答，內容要實用、可直接拿進教室使用。語言難度嚴格控制在目標等級內。"""

        st.success("✅ 提示詞已生成！")
        st.markdown(f'<div class="output-box">{prompt}</div>', unsafe_allow_html=True)
        st.code(prompt, language=None)
        
        st.download_button(
            label="📥 下載提示詞",
            data=prompt,
            file_name=f"InfoGap_{theme}.txt",
            mime="text/plain"
        )

st.markdown("---")
st.caption("Information Gap 是任務型教學的核心活動之一，能有效促進真實溝通。")
