# 🤖 AI Financial News Sentiment Dashboard (v2)

โปรเจกต์วิเคราะห์อารมณ์และทิศทางของข่าวการเงินโดยใช้ **Gemini 2.5 Flash API** และแสดงผลผ่านหน้าเว็บด้วย **Streamlit**

## 🌟 Features
* **Real-time Analysis**: วิเคราะห์ข่าวรายบรรทัดด้วยโมเดล AI ล่าสุดจาก Google
* **Modern UI**: หน้าเว็บ Dashboard ใช้งานง่าย แบ่งส่วนรับข้อมูลและแสดงผลชัดเจน
* **Data Visualization**: แสดงคะแนน Sentiment (-1.0 ถึง 1.0) ผ่านกราฟแท่ง (Bar Chart) เพื่อการเปรียบเทียบที่รวดเร็ว
* **Market Insight**: คำนวณค่าเฉลี่ยความรู้สึกตลาด (Bullish/Bearish/Neutral) อัตโนมัติ
* **Robust Logic**: ระบบจัดการข้อความและดึงตัวเลขจาก AI อย่างแม่นยำด้วย Regular Expression (Regex)

## 🛠️ Tech Stack
* **Language**: Python 3.10
* **AI Model**: Google Gemini 2.5 Flash
* **SDK**: `google-genai`
* **Frontend**: Streamlit
* **Data Handling**: Pandas

## 🚀 How to Run

1. **Clone Repository**
   ```bash
   git clone [https://github.com/CopimatorKung/AI-Web-Dashboard.git](https://github.com/CopimatorKung/AI-Web-Dashboard.git)
   cd AI-Web-Dashboard
2. **Setup Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
3. **Clone Repository**
   ```bash
   pip install -r requirements.txt
4. **Environment Setup**
   ```bash
   GEMINI_API_KEY=your_api_key_here
5. **Running Websites**
   ```bash
   streamlit run main.py
