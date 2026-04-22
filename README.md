# Vocalize AI: Smart Outbound Call Simulator 📞🚀

Vocalize AI is a professional, standalone AI-driven outbound call simulation system. It is designed to automate the initial touchpoint in the sales funnel—handling intro, pitch, objection handling, and qualification with human-like reasoning.

## 🌟 Key Features
- **Intelligent LLM Brain**: Powered by Mistral AI, delivering realistic, context-aware conversations.
- **Dynamic Interaction**: Simulates Objections (fees, timing, technical concerns) and provides automated call closing.
- **Vocalize Streaming UI**: Premium Streamlit dashboard featuring line-by-line "streaming" message rendering.
- **Advanced Analytics**: Real-time Lead Priority sorting and Conversion Probability (0-100%) scoring.
- **Professional TTS Engine**: High-speed, AI-only voice synthesis with realistic 5-second gaps between turns.
- **Production-Ready Architecture**: Decoupled design that can easily transition from simulation to real-world telephony (Vapi/Retell/Twilio).

## 📂 Project Structure
- `app.py`: The main Vocalize UI Dashboard.
- `main.py`: The simulation engine and conversation logic.
- `tts_engine.py`: Multi-process Text-to-Speech controller.
- `architecture.html`: A beautiful, browser-ready architectural breakdown (Open this for demos!).
- `demo-data.csv`: A sample lead list for immediate testing.

## 🚀 Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API**:
   Add your `MISTRAL_API_KEY` to a `.env` file in the root directory.

3. **Run the Simulator**:
   ```bash
   streamlit run app.py
   ```

## 🛠️ Tech Stack
- **Frontend**: Streamlit (Glassmorphism UI)
- **AI Model**: Mistral Large Latest
- **Voice**: pyttsx3 (SAPI5/nsss)
- **Data**: Pandas & CSV

---
Built with **Vocalize AI Framework** | Designed for Scalable Sales Automation.
