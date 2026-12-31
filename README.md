# 📚 FE Helper - Powered by Adaption

**I made this for students like me. Notes, doubts, PYQ, handwritten checking, all in one app because everything was scattered.**

🔗 **Live App:** https://feapper-fg3ly2gudv96brbzgqn2mx.streamlit.app/
**College:** Rizvi College of Engineering (RCOE)
**Made by:** Saniya wahab 
**Project:** Build With Adaption - GDG On Campus post-workshop hack sprint project december 2026

---

## Why I Built This?

FE students have many subjects, scattered notes, doubts at night when no teacher is available, exam stress, and no one to check handwritten notes.

**so i put everything in one app no login needed**

## ✨ Features

- 📝 **Notes:** Subject-wise clean notes for subjects like EM-2, Physics, Chemistry, ED, BEE, PPS, graphics etc.
- 🤖 **Doubt Solver:** Ask any doubt in Hinglish / English / Marathi/ Hindi 
- 🔬 **AutoScientist Mode:** Adaption answers in Hypothesis -> Evidence -> Conclusion format
- 🔊 **Voice Tutor:** Adaption answer SPEAKS aloud - Learn by listening
- 📸 **Photo to Notes:** Upload photo of handwritten notes -> AI reads & checks it
- 📄 **PYQ Bank:** Previous Year Questions with answers
- 🎯 **Quiz:** Practice MCQs with instant score
- 📊 **Dashboard:** Tracks doubts asked, voice used and PDFs made, with daily streak, weekly goal, task reminders, exam countdown and subject-wise progress. Counts update live when you use Doubt, Voice or Notes.
- 🗓️ **Timetable, 💪 Health, 🎯 Focus Timer, 📊 Progress Tracker** & more

## 🤖 How I Used Adaption? - Implementation Breakdown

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

> Every AI answer in this app comes from Adaption API. 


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
# Then make a .env file like .env.example and put your ADAPTION_API_KEY in it.
streamlit run app.py
```
## 📹 Demo Video
https://drive.google.com/file/d/1F2ro3qFHPuJzptDozLB35rEQYr4YRz_D/view?usp=drivesdk
🙏 Thank you Adaption and GDG for giving this opportunity.

