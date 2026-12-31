import streamlit as st
from openai import OpenAI
import json
import os
from datetime import date
from io import BytesIO

st.set_page_config(page_title="Fe Helper Sem 2", layout="wide")
st.markdown("""<style>.card-blue{background:linear-gradient(135deg,#667eea,#764ba2);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-green{background:linear-gradient(135deg,#11998e,#38ef7d);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-orange{background:linear-gradient(135deg,#f093fb,#f5576c);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-purple{background:linear-gradient(135deg,#4facfe,#00f2fe);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.big{font-size:30px;font-weight:800;color:white;}.small{color:white;font-size:13px;opacity:0.9;}</style>""", unsafe_allow_html=True)

api_key = st.secrets.get("ADAPTION_API_KEY")
if not api_key:
    st.error("API Key not found in Secrets.")
    st.stop()

client = OpenAI(api_key=api_key, base_url="https://api.prod.adaptionlabs.ai/api/v1")
lang = st.sidebar.selectbox("Language / Bhasha", ["English", "Hinglish", "Hindi", "Marathi"])
mode = st.sidebar.radio("Answer Mode", ["Hint Only (Learn)", "Full Answer"])
st.sidebar.caption("Hint Only = Learn with hints, not full answer.")

def ask_adaption(prompt):
    p = prompt
    if mode == "Hint Only (Learn)":
        p = "HINT MODE: Give only hint, 1 next step, 1 common mistake. Do NOT give full answer. " + p
    r = client.chat.completions.create(model="qwen3.5-397b", messages=[{"role": "system", "content": f"You are FE Helper for RCOE FE Sem 2, Mumbai University NEP 2020. Answer in {lang}, FE level only."}, {"role": "user", "content": p}])
    return r.choices[0].message.content

SEM2 = ["Applied Mathematics 2", "Physics of Measurement and Sensor", "Engineering Materials", "Graphics", "Python", "Data Structure", "Indian Knowledge System"]
TOPICS = {"Applied Mathematics 2": ["Differential Equations", "Matrices", "Complex Numbers", "Vector Calculus", "Fourier Series"], "Physics of Measurement and Sensor": ["Sensors", "Measurement Errors", "Transducers", "Temperature Sensor", "Pressure Sensor"], "Engineering Materials": ["Metals", "Polymers", "Ceramics", "Composites", "Material Properties"], "Graphics": ["Orthographic Projection", "Isometric View", "Sectional Views", "AutoCAD Basics"], "Python": ["Loops", "Functions", "Lists", "Dictionaries", "File Handling", "OOP"], "Data Structure": ["Arrays", "Linked List", "Stack", "Queue", "Trees", "Graphs", "Sorting"], "Indian Knowledge System": ["Vedic Maths", "Ancient Indian Science", "Yoga", "Ayurveda", "Indian Astronomy"]}

MU_PYQ = {
"Sem 1 - Applied Mathematics 1": {"2026": ["Q1. Solve (D2+9)y=sin 3x", "Q2. Find eigenvalues of [[3,1],[1,3]]", "Q3. Expand e^x using Maclaurin series"], "2025": ["Q1. Solve dy/dx+3y=e^2x", "Q2. Find rank of [[1,2,1],[2,3,2],[1,1,1]]", "Q3. Find nth derivative of e^2x"], "2024": ["Q1. Solve (D2+4)y=sin 2x", "Q2. Find rank of [[1,2,3],[2,3,4],[3,4,5]]", "Q3. If u=x2+y2, find du/dx"], "2023": ["Q1. Solve dy/dx+2y=e^x", "Q2. Find eigenvalues of [[2,1],[1,2]]", "Q3. Expand sin x using Taylor series"]},
"Sem 1 - Applied Physics 1": {"2026": ["Q1. Explain interference + Young's double slit", "Q2. What is laser? Types + uses", "Q3. Explain superconductors"], "2025": ["Q1. Explain diffraction + grating", "Q2. What is optical fibre? Types", "Q3. Explain Hall effect"], "2024": ["Q1. What is interference? Young's double slit", "Q2. Define laser, properties", "Q3. What is superconductivity?"], "2023": ["Q1. Explain diffraction grating", "Q2. What is fibre optics? Types", "Q3. Explain Hall effect"]},
"Sem 1 - Applied Chemistry 1": {"2026": ["Q1. Hardness of water + EDTA method", "Q2. Corrosion + prevention", "Q3. Polymers + biodegradable"], "2025": ["Q1. Lubricants + types", "Q2. Fuel + HCV vs LCV", "Q3. Green chemistry"], "2024": ["Q1. Hardness of water? EDTA", "Q2. Corrosion + prevention", "Q3. Polymer? Types"], "2023": ["Q1. Lubricants", "Q2. Fuel + calorific value", "Q3. Green chemistry"]},
"Sem 1 - Engineering Mechanics": {"2026": ["Q1. Lami's theorem + example", "Q2. Resultant of 10N, 15N at 90 deg", "Q3. Friction + laws"], "2025": ["Q1. Centroid of rectangle + triangle", "Q2. Equilibrium + FBD", "Q3. Moment of inertia of circle"], "2024": ["Q1. Lami's theorem", "Q2. Resultant 10N, 20N at 60 deg", "Q3. Friction laws"], "2023": ["Q1. Centroid of triangle", "Q2. Equilibrium", "Q3. Moment of inertia of rectangle"]},
"Sem 1 - Basic Electrical Engineering": {"2026": ["Q1. Ohm's + Kirchhoff's laws", "Q2. Transformer + EMF equation", "Q3. 3-phase Star vs Delta"], "2025": ["Q1. AC vs DC + RMS", "Q2. Single phase motor", "Q3. Power in series + parallel"], "2024": ["Q1. Ohm's + Kirchhoff's", "Q2. Current in series", "Q3. Transformer"], "2023": ["Q1. AC vs DC?", "Q2. Single phase motor", "Q3. Power in 3-phase"]},
"Sem 1 - Engineering Graphics": {"2026": ["Q1. Orthographic of prism", "Q2. Isometric of cube", "Q3. Sectional view"], "2025": ["Q1. Front + top of cylinder", "Q2. AutoCAD Line, Circle, Trim", "Q3. Isometric of L-block"], "2024": ["Q1. Orthographic of cube", "Q2. Isometric of cone", "Q3. Sectional view"], "2023": ["Q1. Front + top of cone", "Q2. AutoCAD basics", "Q3. Isometric of step block"]},
"Sem 2 - Applied Mathematics 2": {"2026": ["Q1. Solve (D2+16)y=cos 4x", "Q2. Fourier series of x^2", "Q3. Gradient + divergence"], "2025": ["Q1. Solve dy/dx+y/x=x^3", "Q2. Curl of F", "Q3. Roots of z^2+9=0"], "2024": ["Q1. Solve (D2+9)y=cos 3x", "Q2. Fourier series of x", "Q3. Gradient of x2+y2"], "2023": ["Q1. Solve dy/dx+y/x=x2", "Q2. Divergence of F", "Q3. Roots of z2+4=0"]},
"Sem 2 - Physics of Measurement and Sensor": {"2026": ["Q1. Sensor classification + examples", "Q2. RTD + Thermocouple", "Q3. Calibration + errors"], "2025": ["Q1. LVDT working", "Q2. Transducer vs Sensor", "Q3. Pressure sensor types"], "2024": ["Q1. Sensor types", "Q2. RTD + Thermocouple", "Q3. Measurement error types"], "2023": ["Q1. LVDT working", "Q2. Transducer vs Sensor", "Q3. Strain gauge"]},
"Sem 2 - Engineering Materials": {"2026": ["Q1. Composite + uses", "Q2. Stress-strain curve", "Q3. Smart materials"], "2025": ["Q1. Metals vs polymers vs ceramics", "Q2. Alloy types", "Q3. Nanomaterials"], "2024": ["Q1. Composite types", "Q2. Metals vs polymers", "Q3. Ceramics"], "2023": ["Q1. Stress-strain curve", "Q2. Alloy types", "Q3. Smart materials"]},
"Sem 2 - Graphics": {"2026": ["Q1. Orthographic of hexagonal prism", "Q2. Isometric of sphere", "Q3. AutoCAD Extrude"], "2025": ["Q1. Front + top of pyramid", "Q2. Isometric of V-block", "Q3. Sectional view"], "2024": ["Q1. Orthographic of cube", "Q2. Isometric of cylinder", "Q3. Sectional view"], "2023": ["Q1. Front + top of cone", "Q2. AutoCAD commands", "Q3. Isometric of L-block"]},
"Sem 2 - Python": {"2026": ["Q1. Python prime 1-100", "Q2. Dictionary methods", "Q3. OOP Class Student"], "2025": ["Q1. Factorial recursion", "Q2. List vs tuple vs set", "Q3. Read + write file"], "2024": ["Q1. Check prime", "Q2. List vs tuple", "Q3. Factorial function"], "2023": ["Q1. Fibonacci", "Q2. OOP Class + Object", "Q3. Read file"]},
"Sem 2 - Data Structure": {"2026": ["Q1. Stack Push/Pop", "Q2. BST insertion", "Q3. Bubble vs Quick Sort"], "2025": ["Q1. Linked List insertion", "Q2. Queue types", "Q3. Binary Search"], "2024": ["Q1. Stack Push/Pop", "Q2. Linked List vs Array", "Q3. Bubble Sort"], "2023": ["Q1. Queue types", "Q2. Binary Tree traversal", "Q3. Linear Search"]},
"Sem 2 - Indian Knowledge System": {"2026": ["Q1. Vedic Maths Sutras", "Q2. Aryabhatta + Bhaskara", "Q3. Ayurveda + Yoga"], "2025": ["Q1. Ancient astronomy", "Q2. Sushruta Samhita", "Q3. Indian number system"], "2024": ["Q1. Vedic Maths Sutra", "Q2. Aryabhatta", "Q3. Yoga + Ayurveda"], "2023": ["Q1. Ancient astronomy", "Q2. Sushruta Samhita", "Q3. Indian number system"]}
}

DATA_FILE = "fe_helper_data.json"
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f:
                return json.load(f)
        except Exception:
            pass
    return {"notes": 0, "tasks_done": [], "pyq": 0}

def save_data():
    try:
        with open(DATA_FILE, "w") as f:
            json.dump({"notes": st.session_state.notes_count, "tasks_done": list(st.session_state.done_tasks), "pyq": st.session_state.pyq_count}, f)
    except Exception:
        pass

def make_pdf(title, content):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        buf = BytesIO()
        c = canvas.Canvas(buf, pagesize=A4)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 800, title[:80])
        c.setFont("Helvetica", 11)
        y = 770
        for line in content.split("\n"):
            chunks = [line[i:i+90] for i in range(0, len(line), 90)] or [""]
            for chunk in chunks:
                if y < 50:
                    c.showPage(); c.setFont("Helvetica", 11); y = 800
                c.drawString(50, y, chunk); y -= 15
        c.setFont("Helvetica-Oblique", 9)
        c.drawString(50, 30, "FE Helper Sem 2 | Mumbai University NEP 2020 | Powered by Adaption")
        c.save(); buf.seek(0)
        return buf.getvalue()
    except Exception:
        return None

if "saved" not in st.session_state:
    d = load_data()
    st.session_state.notes_count = d.get("notes", 0)
    st.session_state.done_tasks = set(d.get("tasks_done", []))
    st.session_state.pyq_count = d.get("pyq", 0)
    st.session_state.chat = []
    st.session_state.my_notes_text = ""
    st.session_state.game_score = 0
    st.session_state.task_reminders = []
    st.session_state.doubt_count = 0
    st.session_state.voice_count = 0
    st.session_state.pdf_count = 0
    st.session_state.streak = 1
    st.session_state.goal = 10
    st.session_state.saved = True

st.title("Fe Helper - Sem 2")
st.caption("RCOE FE AI-DS | Mumbai University NEP 2020 | Powered by Adaption")
prog_top = min(100, st.session_state.notes_count * 5 + len(st.session_state.done_tasks) * 10 + st.session_state.pyq_count * 2)
c1, c2, c3, c4 = st.columns(4)
with c1: st.markdown(f"<div class='card-blue'><div class='big'>Notes {st.session_state.notes_count}</div><div class='small'>Notes Generated</div></div>", unsafe_allow_html=True)
with c2: st.markdown(f"<div class='card-green'><div class='big'>Tasks {len(st.session_state.done_tasks)}</div><div class='small'>Tasks Done</div></div>", unsafe_allow_html=True)
with c3: st.markdown(f"<div class='card-orange'><div class='big'>PYQ {st.session_state.pyq_count}</div><div class='small'>MCQs Solved</div></div>", unsafe_allow_html=True)
with c4: st.markdown(f"<div class='card-purple'><div class='big'>{prog_top}%</div><div class='small'>Your Progress</div></div>", unsafe_allow_html=True)
st.progress(prog_top)

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13, tab14, tab15, tab16, tab17 = st.tabs(["Notes", "Doubt", "Tasks", "Progress", "PYQ", "Scribe", "RAG Notes", "Voice", "Health", "Timetable", "Quiz Game", "Scam Check", "Benefits", "MU PYQ Bank", "Calendar", "AR Mode", "📊 Dashboard"])

with tab1:
    st.subheader("Sem 2 Notes")
    subject = st.selectbox("Subject", SEM2, key="s1")
    topic_c = st.selectbox("Topic", TOPICS[subject], key="t1")
    topic = st.text_input("Or type topic", value=topic_c, key="topic1")
    if st.button("Generate Notes", key="btn_notes"):
        with st.spinner("Generating..."):
            notes_text = ask_adaption(f"Sem 2 Subject: {subject}, Topic: {topic}. Give Definition, Formula, 1 Example, 1 Exam Tip.")
            st.write(notes_text)
            st.session_state.notes_count += 1
            save_data()
            pdf_data = make_pdf(f"FE Helper Notes - {subject} - {topic}", notes_text)
            if pdf_data:
                st.session_state.pdf_count += 1
                st.download_button("Download Notes as PDF", data=pdf_data, file_name=f"Notes-{topic}.pdf", mime="application/pdf")
            else:
                st.info("Add reportlab to requirements.txt for PDF.")

with tab2:
    st.subheader("Doubt Solver")
    sci_mode = st.checkbox("🔬 Use AutoScientist Mode", key="sci")
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["text"])
    doubt = st.chat_input("Ask Sem 2 doubt...")
    if doubt:
        st.session_state.chat.append({"role": "user", "text": doubt})
        with st.chat_message("user"):
            st.markdown(doubt)
        ans = ask_adaption(f"Sem 2 doubt: {doubt}. {'Answer like AutoScientist: 1. Hypothesis, 2. Evidence, 3. Example, 4. Conclusion.' if sci_mode else 'Give definition, 1 example'}")
        st.session_state.doubt_count += 1
        st.session_state.chat.append({"role": "assistant", "text": ans})
        with st.chat_message("assistant"):
            st.markdown(ans)

with tab3:
    st.subheader("Sem 2 Tasks")
    if "custom_tasks" not in st.session_state:
        st.session_state.custom_tasks = []
    new_task = st.text_input("Add your own task", placeholder="e.g. Maths assignment page 5", key="new_task_input")
    if st.button("Add Task", key="btn_add_task") and new_task.strip():
        st.session_state.custom_tasks.append(new_task.strip())
        st.rerun()
    tasks_list = ["Applied Maths 2 - Differential Equations Assignment", "Python - Stack using List program", "Data Structure - Linked List 5 PYQs", "Graphics - Orthographic Projection 2 Drawings", "Physics of Measurement - Sensors Types"] + st.session_state.custom_tasks
    def update_task(t):
        if st.session_state[f"task_{t}"]:
            st.session_state.done_tasks.add(t)
        else:
            st.session_state.done_tasks.discard(t)
        save_data()
    for t in tasks_list:
        st.checkbox(t, value=(t in st.session_state.done_tasks), key=f"task_{t}", on_change=update_task, args=(t,))
    st.success(f"Tasks Done: {len([t for t in tasks_list if t in st.session_state.done_tasks])}/{len(tasks_list)}")
with tab4:
    st.subheader("My Progress")
    st.progress(prog_top)
    st.success(f"Total Progress: {prog_top}%")
    st.write(f"Notes: {st.session_state.notes_count} | Tasks: {len(st.session_state.done_tasks)} | PYQ: {st.session_state.pyq_count}")

with tab5:
    st.subheader("PYQ + Mock Test")
    pyq_sub = st.selectbox("PYQ Subject", SEM2, key="s2")
    pyq_year = st.selectbox("Select PYQ Year", ["2026", "2025", "2024", "2023"], key="pyq_year")
    if st.button("Generate 5 MCQs", key="btn_pyq"):
        pyq_text = ask_adaption(f"Generate 5 MCQs like MU NEP 2020 {pyq_sub} {pyq_year} PYQ pattern with answers, simple {lang}.")
        st.write(pyq_text)
        st.session_state.pyq_count += 5
        save_data()
        pdf_data = make_pdf(f"PYQ - {pyq_sub} - {pyq_year}", pyq_text)
        if pdf_data:
            st.session_state.pdf_count += 1
            st.download_button("Download PYQ as PDF", data=pdf_data, file_name=f"PYQ-{pyq_sub}-{pyq_year}.pdf", mime="application/pdf")

with tab6:
    st.subheader("Scribe - Handwritten Notes AI + OCR")
    scribe_sub = st.selectbox("Scribe Subject", SEM2, key="scribe_sub")
    uploaded = st.file_uploader("Upload photo", type=["jpg", "png", "jpeg"], key="scribe_img")
    ocr_text = ""
    if uploaded:
        st.image(uploaded, caption="Your Handwritten Notes", width=300)
        try:
            import pytesseract
            from PIL import Image
            ocr_text = pytesseract.image_to_string(Image.open(uploaded))
            if ocr_text.strip(): st.success(f"OCR Read: {ocr_text}")
            else: st.warning("OCR could not read handwriting. Type 1 line below.")
        except Exception:
            st.info("OCR not available. Type 1 line below.")
    scribe_text = st.text_input("Type 1 line from photo", value=ocr_text, key="scribe_text")
    scribe_q = st.text_input("Ask: Is this step correct?", value="Check my steps, give hint", key="scribe_q")
    if st.button("Check My Notes", key="btn_scribe"):
        if not scribe_text: st.warning("Type 1 line first.")
        else: st.write(ask_adaption(f"Scribe Tutor {scribe_sub}. Student wrote: {scribe_text}. Asks: {scribe_q}. Give hint, next step, common mistake."))

with tab7:
    st.subheader("RAG - Chat With YOUR Notes")
    my_notes = st.text_area("Paste your notes here", height=150, value=st.session_state.my_notes_text, key="rag_notes")
    if st.button("Save My Notes", key="btn_rag_save"):
        st.session_state.my_notes_text = my_notes
        st.success("Your notes saved for RAG!")
    rag_q = st.text_input("Ask question from YOUR notes", key="rag_q")
    if st.button("Ask From My Notes", key="btn_rag"):
        if not st.session_state.my_notes_text: st.warning("First paste notes above.")
        else: st.write(ask_adaption(f"Answer ONLY from these notes: {st.session_state.my_notes_text}. Question: {rag_q}. If not in notes, say 'Not in your notes'."))

with tab8:
    st.subheader("Voice Tutor")
    audio = st.audio_input("Tap to record your doubt", key="voice_audio")
    if audio: st.audio(audio)
    voice_q = st.text_input("What did you say? Type here", value="Euler theorem", key="voice_q")
    if st.button("Ask Voice Tutor", key="btn_voice"):
        voice_ans = ask_adaption(f"Voice Tutor: {voice_q}. Answer in simple spoken style, max 5 lines, in {lang}.")
        st.session_state.voice_count += 1
        st.write(voice_ans)
        try:
            from gtts import gTTS
            clean = voice_ans.replace("*", "").replace("#", "")
            tts_lang = "hi" if lang in ["Hinglish", "Hindi"] else "en"
            buf = BytesIO()
            gTTS(text=clean[:500], lang=tts_lang).write_to_fp(buf)
            buf.seek(0)
            st.audio(buf, format="audio/mp3")
        except Exception:
            st.info("Add gTTS to requirements.txt for voice.")

with tab9:
    st.subheader("Health Coach")
    exams = st.number_input("How many exams in next 7 days?", 0, 10, 3, key="exams")
    sleep = st.slider("Hours you slept last night", 3, 10, 6, key="sleep")
    if st.button("Make My Health Plan", key="btn_health"):
        st.write(ask_adaption(f"FE student has {exams} exams in 7 days, slept {sleep} hrs. Make 1 day health + study plan in {lang}."))

with tab10:
    st.subheader("Timetable Agent")
    free_hours = st.slider("Free hours per day", 1, 8, 3, key="free_hours")
    weak_sub = st.selectbox("Weak Subject", SEM2, key="weak")
    if st.button("Make My Timetable", key="btn_tt"):
        tt_text = ask_adaption(f"Make 1 day timetable. Free hours: {free_hours}. Weak: {weak_sub}. Include Notes, PYQ, Break, in {lang}.")
        st.write(tt_text)
        pdf_data = make_pdf(f"Timetable - {weak_sub}", tt_text)
        if pdf_data:
            st.session_state.pdf_count += 1
            st.download_button("Download Timetable as PDF", data=pdf_data, file_name="Timetable.pdf", mime="application/pdf")

with tab11:
    st.subheader("Quiz Game")
    st.write(f"Your Score: {st.session_state.game_score} points")
    q_sub = st.selectbox("Game Subject", SEM2, key="game_sub")
    if st.button("New Question", key="btn_game_q"):
        st.write(ask_adaption(f"Give 1 MCQ for FE Sem 2 {q_sub} with 4 options, do NOT give answer yet."))
    if st.button("I Got It Right +10", key="btn_game_score"):
        st.session_state.game_score += 10; st.balloons(); st.rerun()
    if st.button("Reset Score", key="btn_game_reset"):
        st.session_state.game_score = 0; st.rerun()

with tab12:
    st.subheader("Scam Detector")
    scam_msg = st.text_area("Paste internship / job / scholarship message", key="scam_msg")
    if st.button("Check Scam or Real?", key="btn_scam"):
        if scam_msg.strip(): st.write(ask_adaption(f"Scam Detector: {scam_msg}. Tell Scam or Real, 3 red flags, what to do next, in {lang}."))
        else: st.warning("Paste a message first.")

with tab13:
    st.subheader("Benefits Finder")
    benefit_q = st.text_input("Your category / interest", placeholder="FE AI-DS, scholarship, bootcamp", key="benefit_q")
    if st.button("Find Benefits", key="btn_benefits"):
        st.write(ask_adaption(f"FE student benefits for: {benefit_q}. Give scholarships, free bootcamps, hackathons to check, in {lang}."))

with tab14:
    st.subheader("MU PYQ Bank")
    bank_sub = st.selectbox("Subject", list(MU_PYQ.keys()), key="bank_sub")
    bank_year = st.selectbox("Year", list(MU_PYQ[bank_sub].keys()), key="bank_year")
    for q in MU_PYQ[bank_sub][bank_year]:
        st.write(q)
    if st.button("Solve These PYQs", key="btn_bank_solve"):
        st.write(ask_adaption(f"Solve these MU PYQs step by step in {lang}: {MU_PYQ[bank_sub][bank_year]}"))

with tab15:
    st.subheader("Calendar")
    cal_date = st.date_input("Pick a date", value=date.today(), key="cal_date")
    st.write(f"Selected: {cal_date}")
    st.write(f"Pending reminders: {len([t for t in st.session_state.task_reminders if not t['done']])}")

with tab16:
    st.subheader("AR Mode")
    ar_img = st.file_uploader("Upload diagram", type=["jpg", "png", "jpeg"], key="ar_img")
    if ar_img: st.image(ar_img, width=300)
    ar_topic = st.text_input("What is this diagram / topic?", key="ar_topic")
    if st.button("Explain Diagram", key="btn_ar"):
        if ar_topic.strip():
            st.write(ask_adaption(f"AR Tutor: Student pointed camera at FE notes about {ar_topic}. Explain topic, 1 definition, 1 formula, 1 exam tip. Simple {lang}."))
        else:
            st.warning("Type the topic first.")

with tab17:
    st.header("📊 My FE Progress Dashboard")
    st.caption("Powered by Adaption • Live Tracking • Sem 2")
    d = st.session_state.get("doubt_count", 0)
    v = st.session_state.get("voice_count", 0)
    p = st.session_state.get("pdf_count", 0)
    total = d + v + p
    if "streak" not in st.session_state: st.session_state["streak"] = 1
    if "goal" not in st.session_state: st.session_state["goal"] = 10
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("❓ Doubts Asked", d, f"+{d} today")
    c2.metric("🎙️ Voice Used", v, f"+{v} today")
    c3.metric("📄 PDFs Made", p, f"+{p} today")
    c4.metric("🔥 Total Activity", total, "Keep going!")
    st.divider()
    g1, g2 = st.columns(2)
    with g1:
        st.subheader("🔥 Daily Streak")
        st.markdown(f"### {st.session_state['streak']} Days 🔥")
        st.progress(min(st.session_state["streak"] / 7, 1.0))
        st.caption("7-day streak = Sem 2 Topper!")
        if st.button("✅ I Studied Today +1 Streak", key="streak_btn"):
            st.session_state["streak"] += 1; st.rerun()
    with g2:
        st.subheader("🎯 Weekly Goal")
        goal = st.slider("Set your weekly goal", 5, 50, st.session_state["goal"], key="goal_slider")
        st.session_state["goal"] = goal
        st.write(f"Progress: {total} / {goal}")
        st.progress(min(total / goal, 1.0) if goal > 0 else 0)
        if total >= goal:
            st.balloons(); st.success("🎉 Goal Completed! You are a Topper!")
        else:
            st.caption(f"{goal - total} more activities to reach goal!")
    st.divider()
    st.subheader("⏰ Task Reminder + Exam Countdown")
    task = st.text_input("Task", placeholder="Revise Physics", key="dash_task")
    task_date = st.date_input("Date", value=date.today(), key="dash_date")
    task_time = st.time_input("Time", key="dash_time")
    if st.button("Add Reminder", key="dash_add"):
        if task.strip():
            st.session_state.task_reminders.append({"task": task, "date": task_date, "time": task_time, "done": False})
            st.toast(f"Reminder set: {task}"); st.rerun()
        else:
            st.warning("Write a task first.")
    exam_date = st.date_input("Exam Date", value=date.today(), key="dash_exam")
    days_left = (exam_date - date.today()).days
    pending = sum(1 for t in st.session_state.task_reminders if not t["done"])
    if days_left >= 0:
        st.warning(f"Exam in {days_left} days. {pending} tasks pending.")
    for i, t in enumerate(st.session_state.task_reminders):
        t["done"] = st.checkbox(f"{t['task']} - {t['date']} {t['time']}", value=t["done"], key=f"dash_check_{i}")
        if t["date"] == date.today() and not t["done"]:
            st.toast(f"Do it now: {t['task']}")
    st.divider()
    st.subheader("📈 Activity Breakdown")
    if total == 0:
        st.info("Ask a doubt, use Voice or make a PDF - Dashboard will update live!")
    st.bar_chart({"Doubts": [d], "Voice": [v], "PDFs": [p]})
    st.divider()
    st.subheader("📚 Sem 2 Subjects Progress")
    s1 = st.slider("Engineering Maths %", 0, 100, 80, key="sub_maths"); st.progress(s1 / 100)
    s2 = st.slider("Engineering Physics %", 0, 100, 60, key="sub_phy"); st.progress(s2 / 100)
    s3 = st.slider("Engineering Chemistry %", 0, 100, 40, key="sub_chem"); st.progress(s3 / 100)
    s4 = st.slider("BEE / Mechanics %", 0, 100, 50, key="sub_bee"); st.progress(s4 / 100)
    avg = (s1 + s2 + s3 + s4) // 4
    st.success(f"📊 Overall Sem 2 Completion: {avg}%")
    st.divider()
    st.subheader("📝 Recent Activity")
    st.write(f"• Last Doubt Count: {d}")
    st.write(f"• Last Voice Count: {v}")
    st.write(f"• Last PDF Count: {p}")
    st.info("💡 Tip: Ask 1 doubt in AutoScientist Mode daily to keep streak alive!")
    st.divider()
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🔄 Reset Dashboard", key="reset_dash"):
            st.session_state["doubt_count"] = 0
            st.session_state["voice_count"] = 0
            st.session_state["pdf_count"] = 0
            st.session_state["streak"] = 1
            st.rerun()
    with col_b:
        if st.button("📄 Download Progress Report", key="report_btn"):
            report = f"Doubts: {d}\nVoice: {v}\nPDFs: {p}\nStreak: {st.session_state['streak']}\nOverall: {avg}%"
            pdf_data = make_pdf("FE Helper Progress Report", report)
            if pdf_data:
                st.download_button("Download Report PDF", data=pdf_data, file_name="Progress-Report.pdf", mime="application/pdf")
            else:
                st.success(report)

st.markdown("---")
st.write("Built by DsSaniya | Powered by Adaption - qwen3.5-397b | MU NEP 2020 Sem 1 + Sem 2 | FE Helper")
