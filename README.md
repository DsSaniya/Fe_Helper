# 📚 FE Helper - Sem 2 | Powered by Adaption

**One App for All FE AI-DS Students - Notes, Doubt, Voice Tutor, PYQ, Quiz & More**

🔗 **Live App:** https://feapper-fg3ly2gudv96brbzgqn2mx.streamlit.app/
🏫 **College:** Rizvi College of Engineering (RCOE) | FE AI-DS | 
👩‍💻 **Made by:** Saniya wahab 
🏆 **Project:** Build With Adaption - GDG On Campus post-workshop hack sprint project december 2026

---

## 🚀 Why I Built This?

FE students have many subjects, scattered notes, doubts at night when no teacher is available, exam stress, and no one to check handwritten notes.

**FE Helper solves all in ONE app - No Login, Privacy First.**

## ✨ Features - 16 Tools in 1 App

- 📝 **Notes:** Subject-wise clean notes for subjects like EM-2, Physics, Chemistry, ED, BEE, PPS, graphics etc.
- 🤖 **Doubt Solver:** Ask any doubt in Hinglish / English / Marathi/ Hindi 
- 🔬 **AutoScientist Mode:** Adaption answers in Hypothesis -> Evidence -> Conclusion format
- 🔊 **Voice Tutor:** Adaption answer SPEAKS aloud - Learn by listening
- 📸 **Photo to Notes:** Upload photo of handwritten notes -> AI reads & checks it
- 📄 **PYQ Bank:** Previous Year Questions with answers
- 🎯 **Quiz:** Practice MCQs with instant score
- 🧠 **Adaptive Data:** App adapts - Weak subjects show more notes, Strong subjects show revision
- 🗓️ **Timetable, 💪 Health, 🎯 Focus Timer, 📊 Progress Tracker** & more

## 🤖 How I Used Adaption? - Implementation Breakdown

This project is **100% Powered by Adaption**.

**1. What I Used:**
- **API Endpoint:** `https://api.prod.adaptionlabs.ai/api/v1/chat/completions`
- **Custom Model:** `adaption-auto` / `qwen3.5-397b` via Adaption - Auto-routes to best model

**2. Where I Used It:**
- **Doubt Solver:** Every doubt answer comes from Adaption API
- **AutoScientist Mode:** When ticked, Adaption is prompted to think like a scientist - Hypothesis -> Evidence -> Conclusion
- **Adaptive Data:** Adaption responses adapt based on user's Progress + Weak Subjects stored in app
- **Voice Tutor:** Adaption text answer converted to speech for audio learning
- **Photo to Notes:** Adaption checks handwritten notes photo

**3. Why I Chose Adaption?**
Because `adaption-auto` auto-routes to best model, so I get fast + accurate answers for FE students without managing multiple models. One API for all AI features.

> Every AI answer in this app comes from Adaption API. No other AI used.

## 🌍 Global Tech for Local Problem

Global Adaption AI + Indian Mumbai University Syllabus = Solution for Indian FE Students.

**Tech Used:**
- **Python + Streamlit** - the full app and its screen, I dont know much frontend yet so this was easy.
- **Adaption API** - all AI agents, model `adaption-auto` / `qwen3.5-397b`, called through the OpenAI Python library
- **AutoScientist** - deep research-style answers in the Doubt agent.
- **pytesseract + Tesseract OCR** - reads handwritten answers in the Scribe agent.
- **Pillow** - handles uploaded photos.
- **gTTS** - Voice Tutor speaks the answer aloud.
- **ReportLab** - makes download PDF notes option.
- **JSON** - saves student progress so that it doesn't go away on refresh, earlier I had this problem.
- **Streamlit Community Cloud** - live deployment.

## ▶️ How to Run Locally - Setup

```bash
git clone https://github.com/DsSaniya/Fe_Helper.git
cd Fe_Helper 
pip install -r requirements.txt
```
## 📹 Demo Video

🙏 Thank you Adaption and GDG for giving this opportunity.

