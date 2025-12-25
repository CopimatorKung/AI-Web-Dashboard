import streamlit as st
import os
import pandas as pd
from google import genai
from dotenv import load_dotenv


# --- 1. การตั้งค่า AI และ Environment ---
def setup_ai():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("❌ ไม่พบ API Key! กรุณาตรวจสอบไฟล์ .env")
        st.stop()
    return genai.Client(api_key=api_key)


client = setup_ai()

# --- 2. ออกแบบหน้าจอเว็บ (UI) ---
st.set_page_config(page_title="AI News Radar", layout="wide")
st.title("🤖 AI Financial News Dashboard")
st.markdown("วิเคราะห์ทิศทางตลาดจากข่าวสารด้วย **Gemini 2.5 Flash**")

# ส่วนรับข้อมูลจากผู้ใช้
user_input = st.text_area("กรอกพาดหัวข่าว (1 ข่าวต่อ 1 บรรทัด):", height=200,
                          placeholder="เช่น...\nBitcoin hits all-time high\nGold prices drop amid dollar strength")

if st.button("เริ่มวิเคราะห์ข้อมูล"):
    if user_input:
        news_items = [n.strip() for n in user_input.split('\n') if n.strip()]
        results = []

        # แสดงสถานะการทำงาน
        progress_bar = st.progress(0)

        with st.spinner('กำลังคุยกับ Gemini...'):
            for i, news in enumerate(news_items):
                try:
                    # ส่ง Prompt
                    prompt = f"Analyze the sentiment of this financial news: '{news}'. Return ONLY a number between -1.0 and 1.0."
                    response = client.models.generate_content(
                        model="models/gemini-2.5-flash",
                        contents=prompt
                    )

                    score = float(response.text.strip())
                    results.append({"News": news, "Score": score})
                except Exception as e:
                    results.append({"News": news, "Score": 0.0})  # ถ้า Error ให้ค่ากลางเป็น 0

                # อัปเดตแถบความคืบหน้า
                progress_bar.progress((i + 1) / len(news_items))

        # --- 3. การแสดงผลลัพธ์ (Data Visualization) ---
        df = pd.DataFrame(results)

        # แบ่งหน้าจอเป็น 2 คอลัมน์
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("📊 กราฟเปรียบเทียบ Sentiment")
            st.bar_chart(data=df, x="News", y="Score")

        with col2:
            st.subheader("📋 ตารางสรุป")
            st.dataframe(df, use_container_width=True)

            avg_score = df['Score'].mean()
            st.metric("ค่าเฉลี่ยความรู้สึกตลาด", f"{avg_score:.2f}")

            if avg_score > 0.1:
                st.success("🟢 ภาพรวม: ตลาดสดใส (Bullish)")
            elif avg_score < -0.1:
                st.error("🔴 ภาพรวม: ตลาดน่ากังวล (Bearish)")
            else:
                st.warning("🟡 ภาพรวม: ตลาดทรงตัว (Neutral)")

    else:
        st.warning("กรุณาใส่ข้อความข่าวก่อนกดวิเคราะห์นะครับ")
