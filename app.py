import streamlit as st
from openai import OpenAI
import json
import os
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
DATA_FILE = "fe_helper_data.json"
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            return json.load(open(DATA_FILE))
        except:
            return {"notes": 0, "tasks_done": [], "pyq": 0}
    return {"notes": 0, "tasks_done": [], "pyq": 0}
def save_data():
    json.dump({"notes": st.session_state.notes_count, "tasks_done": list(st.session_state.done_tasks), "pyq": st.session_state.pyq_count}, open(DATA_FILE, "w"))
def make_pdf(title, content):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from io import BytesIO
        buf = BytesIO()
        c = canvas.Canvas(buf, pagesize=A4)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 800, title)
        c.setFont("Helvetica", 11)
        y = 770
        for line in content.split("\n"):
            chunks = [line[i:i+90] for i in range(0, len(line), 90)]
            if len(chunks) == 0:
                chunks = [""]
            for chunk in chunks:
                if y < 50:
                    c.showPage()
                    c.setFont("Helvetica", 11)
                    y = 800
                c.drawString(50, y, chunk)
                y = y - 15
        c.setFont("Helvetica-Oblique", 9)
        c.drawString(50, 30, "FE Helper Sem 2 | Mumbai University NEP 2020 | Powered by Adaption")
        c.save()
        buf.seek(0)
        return buf.getvalue()
    except Exception as e:
        return None
if "reminders" not in st.session_state:
    st.session_state.reminders = {}
if "saved" not in st.session_state:
    d = load_data()
    st.session_state.notes_count = d["notes"]
    st.session_state.done_tasks = set(d["tasks_done"])
    st.session_state.pyq_count = d["pyq"]
    st.session_state.chat = []
    st.session_state.saved = True
    st.session_state.my_notes_text = ""
    st.session_state.game_score = 0
if "notes_count" not in st.session_state:
    st.session_state.notes_count = 0
if "done_tasks" not in st.session_state:
    st.session_state.done_tasks = set()
if "pyq_count" not in st.session_state:
    st.session_state.pyq_count = 0
if "chat" not in st.session_state:
    st.session_state.chat = []
if "my_notes_text" not in st.session_state:
    st.session_state.my_notes_text = ""
if "game_score" not in st.session_state:
    st.session_state.game_score = 0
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
    st.title("Fe Helper - Sem 2")
st.caption("RCOE FE AI-DS | Mumbai University NEP 2020 | Powered by Adaption | Model: adaption-auto | AutoScientist Mode | Adaptive Data")
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"<div class='card-blue'><div class='big'>Notes {st.session_state.notes_count}</div><div class='small'>Notes Generated</div></div>", unsafe_allow_html=True)
with c2:
    st.markdown(f"<div class='card-green'><div class='big'>Tasks {len(st.session_state.done_tasks)}</div><div class='small'>Tasks Done</div></div>", unsafe_allow_html=True)
with c3:
    st.markdown(f"<div class='card-orange'><div class='big'>PYQ {st.session_state.pyq_count}</div><div class='small'>MCQs Solved</div></div>", unsafe_allow_html=True)
with c4:
    prog_top = min(100, st.session_state.notes_count * 5 + len(st.session_state.done_tasks) * 10 + st.session_state.pyq_count * 2)
    st.markdown(f"<div class='card-purple'><div class='big'>{prog_top}%</div><div class='small'>Your Progress</div></div>", unsafe_allow_html=True)
st.progress(prog_top)
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13, tab14, tab15, tab16, tab17 = st.tabs(["Notes", "Doubt", "Tasks", "Progress", "PYQ", "Scribe", "RAG Notes", "Voice", "Health", "Timetable", "Quiz Game", "Scam Check", "Benefits", "MU PYQ Bank", "Calendar", "AR Mode", "📊 Dashboard"])
with tab1:
    st.subheader("Sem 2 Notes")
    subject = st.selectbox("Subject", SEM2, key="s1")
    topic_c = st.selectbox("Topic", TOPICS[subject], key="t1")
    topic = st.text_input("Or type topic", value=topic_c)
    if st.button("Generate Notes"):
        with st.spinner("Generating..."):
            notes_text = ask_adaption(f"Sem 2 Subject: {subject}, Topic: {topic}. Give Definition, Formula, 1 Example, 1 Exam Tip.")
            st.write(notes_text)
            st.session_state.notes_count += 1
            save_data()
            st.success("Notes saved!")
            pdf_data = make_pdf(f"FE Helper Notes - {subject} - {topic}", notes_text)
            if pdf_data:
                st.download_button("Download Notes as PDF", data=pdf_data, file_name=f"Notes-{topic}.pdf", mime="application/pdf")
            else:
                st.info("PDF library not installed. Add reportlab to requirements.txt")
with tab2:
    st.subheader("Doubt Solver")
    sci_mode = st.checkbox("🔬 Use AutoScientist Mode - Scientific Step-by-Step")
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["text"])
    doubt = st.chat_input("Ask Sem 2 doubt...")
    if doubt:
        st.session_state.chat.append({"role": "user", "text": doubt})
        ans = ask_adaption(f"Sem 2 doubt: {doubt}. {'Answer like AutoScientist: 1. Hypothesis, 2. Evidence, 3. Example, 4. Conclusion.' if sci_mode else 'Give definition, 1 example'} Simple Hinglish + English.")
        st.session_state.chat.append({"role": "assistant", "text": ans})
        with st.chat_message("assistant"):
            st.markdown(ans)
with tab3:
    st.subheader("Sem 2 Tasks")
    tasks_list = ["Applied Maths 2 - Differential Equations Assignment", "Python - Stack using List program", "Data Structure - Linked List 5 PYQs", "Graphics - Orthographic Projection 2 Drawings", "Physics of Measurement - Sensors Types"]
    for t in tasks_list:
        checked = st.checkbox(t, value=(t in st.session_state.done_tasks), key=f"task_{t}")
        if checked:
            st.session_state.done_tasks.add(t)
        else:
            st.session_state.done_tasks.discard(t)
    save_data()
    st.success(f"Tasks Done: {len(st.session_state.done_tasks)}/{len(tasks_list)}")
with tab4:
    st.subheader("My Progress")
    total = min(100, st.session_state.notes_count * 5 + len(st.session_state.done_tasks) * 10 + st.session_state.pyq_count * 2)
    st.progress(total)
    st.success(f"Total Progress: {total}%")
    st.write(f"Notes: {st.session_state.notes_count} | Tasks: {len(st.session_state.done_tasks)} | PYQ: {st.session_state.pyq_count}")
with tab5:
    st.subheader("PYQ + Mock Test")
    pyq_sub = st.selectbox("PYQ Subject", SEM2, key="s2")
    pyq_year = st.selectbox("Select PYQ Year", ["2026", "2025", "2024", "2023"], key="pyq_year")
    if st.button("Generate 5 MCQs"):
        pyq_text = ask_adaption(f"Generate 5 MCQs like MU NEP 2020 {pyq_sub} {pyq_year} PYQ pattern with answers, simple {lang}.")
        st.write(pyq_text)
        st.session_state.pyq_count += 5
        save_data()
        st.success("PYQ solved!")
        pdf_data = make_pdf(f"PYQ - {pyq_sub} - {pyq_year}", pyq_text)
        if pdf_data:
            st.download_button("Download PYQ as PDF", data=pdf_data, file_name=f"PYQ-{pyq_sub}-{pyq_year}.pdf", mime="application/pdf")
with tab6:
    st.subheader("Scribe - Handwritten Notes AI + OCR")
    scribe_sub = st.selectbox("Scribe Subject", SEM2, key="scribe_sub")
    uploaded = st.file_uploader("Upload photo - Use Back Camera", type=["jpg", "png", "jpeg"], key="scribe_img")
    ocr_text = ""
    if uploaded:
        st.image(uploaded, caption="Your Handwritten Notes", width=300)
        try:
            import pytesseract
            from PIL import Image
            img = Image.open(uploaded)
            ocr_text = pytesseract.image_to_string(img)
            if ocr_text.strip() == "":
                st.warning("OCR could not read handwriting. Type 1 line below.")
                ocr_text = ""
            else:
                st.success(f"OCR Read: {ocr_text}")
        except:
            st.info("OCR not available. Type 1 line below.")
    scribe_text = st.text_input("Type 1 line from photo", value=ocr_text)
    scribe_q = st.text_input("Ask: Is this step correct?", value="Check my steps, give hint, don't give full answer")
    if st.button("Check My Notes - OCR + AI"):
        final_text = scribe_text if scribe_text else ocr_text
        if not final_text:
            st.warning("Type 1 line first.")
        else:
            scribe_ans = ask_adaption(f"Scribe Tutor {scribe_sub}. Student wrote: {final_text}. Asks: {scribe_q}. Give hint, next step, common mistake. Do NOT give full solution.")
            st.write(scribe_ans)
            pdf_data = make_pdf(f"Scribe Hint - {scribe_sub}", scribe_ans)
            if pdf_data:
                st.download_button("Download Hint as PDF", data=pdf_data, file_name="Scribe-Hint.pdf", mime="application/pdf")
with tab7:
    st.subheader("RAG - Chat With YOUR Notes")
    st.write("Paste notes, AI answers ONLY from your notes.")
    my_notes = st.text_area("Paste your notes here", height=150, value=st.session_state.my_notes_text)
    if st.button("Save My Notes"):
        st.session_state.my_notes_text = my_notes
        st.success("Your notes saved for RAG!")
    rag_q = st.text_input("Ask question from YOUR notes")
    if st.button("Ask From My Notes"):
        if not st.session_state.my_notes_text:
            st.warning("First paste notes above.")
        else:
            st.write(ask_adaption(f"Answer ONLY from these notes: {st.session_state.my_notes_text}. Question: {rag_q}. If not in notes, say 'Not in your notes'."))
with tab8:
    st.subheader("Voice Tutor - Hear Explanation")
    audio = st.audio_input("Tap to record your doubt")
    if audio:
        st.audio(audio)
    voice_q = st.text_input("What did you say? Type here", value="Euler theorem")
    if st.button("Ask Voice Tutor - Explain + Speak"):
        voice_ans = ask_adaption(f"Voice Tutor: Student asks: {voice_q}. Answer in simple spoken style, short sentences, max 5 lines. In {lang}.")
        st.write(voice_ans)
        clean = voice_ans.replace("*", "").replace("#", "").replace(":", ".")
        from gtts import gTTS
        from io import BytesIO
        tts_lang = "hi" if lang in ["Hinglish", "Hindi"] else "en"
        tts = gTTS(text=clean[:500], lang=tts_lang, slow=False)
        buf = BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        st.audio(buf, format="audio/mp3")
        st.success("Tap Play above to HEAR explanation!")
with tab9:
    st.subheader("Health Coach")
    exams = st.number_input("How many exams in next 7 days?", 0, 10, 3)
    sleep = st.slider("Hours you slept last night", 3, 10, 6)
    if st.button("Make My Health Plan"):
        st.write(ask_adaption(f"FE student has {exams} exams in 7 days, slept {sleep} hrs. Make 1 day health + study plan. Simple {lang}."))

with tab10:
    st.subheader("Timetable Agent")
    free_hours = st.slider("Free hours per day", 1, 8, 3)
    weak_sub = st.selectbox("Weak Subject", SEM2, key="weak")
    if st.button("Make My Timetable"):
        tt_text = ask_adaption(f"Make 1 day timetable. Free hours: {free_hours}. Weak: {weak_sub}. Include Notes, PYQ, Break. Simple {lang}.")
        st.write(tt_text)
        pdf_data = make_pdf(f"Timetable - {weak_sub}", tt_text)
        if pdf_data:
            st.download_button("Download Timetable as PDF", data=pdf_data, file_name="Timetable.pdf", mime="application/pdf")
with tab11:
    st.subheader("Quiz Game - Play With Friends")
    st.write(f"Your Score: {st.session_state.game_score} points")
    q_sub = st.selectbox("Game Subject", SEM2, key="game_sub")
    if st.button("New Question"):
        st.write(ask_adaption(f"Give 1 MCQ for FE Sem 2 {q_sub} with 4 options, do NOT give answer yet."))
    if st.button("I Got It Right +10"):
        st.session_state.game_score += 10
        st.balloons()
        st.success(f"+10! Total: {st.session_state.game_score}")
    if st.button("Reset Score"):
        st.session_state.game_score = 0
with tab12:
    st.subheader("Scam Detector")
    scam_msg = st.text_area("Paste internship / job / scholarship message")
    if st.button("Check Scam or Real?"):
        st.write(ask_adaption(f"Scam Detector: Check this message: {scam_msg}. Tell SCAM or REAL, Why, 3 Red Flags. Simple {lang}."))
with tab13:
    st.subheader("Benefits Navigator")
    category = st.selectbox("Category", ["General", "OBC", "SC", "ST", "EWS", "TFWS"])
    income = st.selectbox("Family Income", ["Below 1 Lakh", "1-2.5 Lakh", "2.5-8 Lakh", "Above 8 Lakh"])
    if st.button("Check My Benefits"):
        st.write(ask_adaption(f"Benefits for Maharashtra FE student. Category: {category}, Income: {income}. List 5 scholarships + how to apply. Simple {lang}."))
with tab14:
    st.subheader("MU NEP 2020 PYQ Bank - Sem 1 + Sem 2 - 2023 to 2026")
    mu_sem = st.selectbox("Select Semester", ["Sem 1", "Sem 2"], key="mu_sem")
    if mu_sem == "Sem 1":
        mu_sub_list = ["Sem 1 - Applied Mathematics 1", "Sem 1 - Applied Physics 1", "Sem 1 - Applied Chemistry 1", "Sem 1 - Engineering Mechanics", "Sem 1 - Basic Electrical Engineering", "Sem 1 - Engineering Graphics"]
    else:
        mu_sub_list = ["Sem 2 - Applied Mathematics 2", "Sem 2 - Physics of Measurement and Sensor", "Sem 2 - Engineering Materials", "Sem 2 - Graphics", "Sem 2 - Python", "Sem 2 - Data Structure", "Sem 2 - Indian Knowledge System"]
    mu_sub = st.selectbox("Select Subject", mu_sub_list, key="mu_sub")
    mu_year = st.selectbox("Select Year", ["2026", "2025", "2024", "2023"], key="mu_year")
    if st.button("Show MU PYQ"):
        qs = MU_PYQ.get(mu_sub, {}).get(mu_year, ["PYQ not added yet."])
        st.write(f"**{mu_sub} - {mu_year} - MU NEP 2020**")
        for q in qs:
            st.write(f"- {q}")
        if st.button("Get Hint Solution"):
            st.write(ask_adaption(f"Give hint solution for MU PYQs: {qs} for {mu_sub}. Hint, next step, common mistake. Do NOT give full answer. Simple {lang}."))
    if st.button("Generate More PYQ Like MU Pattern"):
        st.write(ask_adaption(f"Generate 5 more like MU NEP 2020 {mu_sub} {mu_year} PYQ pattern. Simple {lang}."))
with tab15:
    st.subheader("Calendar - Click Any Day, Add Reminder")
    import datetime
    import calendar as cal
    today = datetime.date.today()
    sel_year = st.selectbox("Year", [2025, 2026, 2027], index=1)
    sel_month = st.selectbox("Month", list(range(1, 13)), index=today.month - 1, format_func=lambda x: cal.month_name[x])
    st.write(f"**{cal.month_name[sel_month]} {sel_year} - Tap a day**")
    dcols = st.columns(7)
    for i, dname in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        dcols[i].markdown(f"**{dname}**")
    month_cal = cal.monthcalendar(sel_year, sel_month)
    for week in month_cal:
        wcols = st.columns(7)
        for i, day in enumerate(week):
            if day == 0:
                wcols[i].write("")
            else:
                date_str = f"{sel_year}-{sel_month:02d}-{day:02d}"
                has_rem = "📌" if date_str in st.session_state.reminders else ""
                if wcols[i].button(f"{day} {has_rem}", key=f"cal_{date_str}"):
                    st.session_state.selected_cal_date = date_str
                    st.rerun()
    sel_date = st.session_state.get("selected_cal_date", str(today))
    st.write(f"Selected Date: **{sel_date}**")
    rem_task = st.text_input(f"Add reminder for {sel_date}", key="rem_task_input")
    rem_time = st.time_input("Time", key="rem_time_input")
    if st.button("Add Reminder to This Day"):
        if rem_task:
            if sel_date not in st.session_state.reminders:
                st.session_state.reminders[sel_date] = []
            st.session_state.reminders[sel_date].append(f"{rem_time} - {rem_task}")
            json.dump(st.session_state.reminders, open("reminders.json", "w"))
            st.success(f"Reminder added for {sel_date}: {rem_task}")
            st.balloons()
    st.subheader("All Your Reminders")
    if not st.session_state.reminders:
        st.write("No reminders yet. Click any day above and add.")
    else:
        for d in sorted(st.session_state.reminders.keys()):
            st.write(f"**{d}:**")
            for r in st.session_state.reminders[d]:
                st.write(f"- {r}")
    if st.button("Ask Agent - What to Study Today?"):
        st.write(ask_adaption(f"Multi-API Agent: Reminders {st.session_state.reminders}. Make today's plan: 1 Notes + 1 PYQ + 1 Task. Simple {lang}."))
with tab16:
    st.subheader("AR Mode - Point Camera at Notes")
    st.write("Back Camera: Use Upload, not front camera. Take photo, type topic, AI explains.")
    ar_img = st.file_uploader("Take photo of notes - Back Camera", type=["jpg", "png", "jpeg"], key="ar_img")
    if ar_img:
        st.image(ar_img, caption="AR View", width=300)
    ar_topic = st.text_input("What is in photo? Type topic - Example: Lami's theorem")
    if st.button("Explain What Camera Sees - AR"):
        if not ar_topic:
            st.warning("Type topic from photo first.")
        else:
                 pass
with tab17:
    st.header("📊 My FE Progress Dashboard")
    st.caption("Powered by Adaption • Live Tracking • Sem 2")

    # --- Get counts ---
    d = st.session_state.get("doubt_count", 0)
    v = st.session_state.get("voice_count", 0)
    p = st.session_state.get("pdf_count", 0)
    total = d + v + p

    # --- Streak Logic ---
    if "streak" not in st.session_state:
        st.session_state["streak"] = 1
    if "goal" not in st.session_state:
        st.session_state["goal"] = 10

    # --- Top 4 Metrics ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("❓ Doubts Asked", d, f"+{d} today")
    c2.metric("🎙️ Voice Used", v, f"+{v} today")
    c3.metric("📄 PDFs Made", p, f"+{p} today")
    c4.metric("🔥 Total Activity", total, "Keep going!")

    st.divider()

    # --- Streak + Goal ---
    g1, g2 = st.columns(2)
with g1:
        st.subheader("🔥 Daily Streak")
        st.markdown(f"### {st.session_state['streak']} Days 🔥")
        st.progress(min(st.session_state["streak"] / 7, 1.0))
        st.caption("7-day streak = Sem 2 Topper!")
        if st.button("✅ I Studied Today +1 Streak"):
            st.session_state["streak"] += 1
            st.rerun()
with g2:
        st.subheader("🎯 Weekly Goal")
        goal = st.slider("Set your weekly goal", 5, 50, st.session_state["goal"])
        st.session_state["goal"] = goal
        st.write(f"Progress: {total} / {goal}")
        st.progress(min(total / goal, 1.0) if goal > 0 else 0)
        if total >= goal:
            st.balloons()
            st.success("🎉 Goal Completed! You are a Topper!")
        else:
            st.caption(f"{goal - total} more activities to reach goal!")
    st.divider()

    # --- Chart ---
    st.subheader("📈 Activity Breakdown")
    if total == 0:
        st.info("Ask a doubt, use Voice or make a PDF - Dashboard will update live!")
        st.bar_chart({"Doubts": [0], "Voice": [0], "PDFs": [0]})
    else:
        st.bar_chart({"Doubts": [d], "Voice": [v], "PDFs": [p]})
        st.caption("Blue = Doubts, Red = Voice, Green = PDFs")

    st.divider()

    # --- Subjects ---
    st.subheader("📚 Sem 2 Subjects Progress")
    s1 = st.slider("Engineering Maths %", 0, 100, 80)
    st.progress(s1 / 100)
    s2 = st.slider("Engineering Physics %", 0, 100, 60)
    st.progress(s2 / 100)
    s3 = st.slider("Engineering Chemistry %", 0, 100, 40)
    st.progress(s3 / 100)
    s4 = st.slider("BEE / Mechanics %", 0, 100, 50)
    st.progress(s4 / 100)
    avg = (s1 + s2 + s3 + s4) // 4
    st.success(f"📊 Overall Sem 2 Completion: {avg}%")

    st.divider()

    # --- Recent Activity + Tips ---
    st.subheader("📝 Recent Activity")
    st.write(f"• Last Doubt Count: {d}")
    st.write(f"• Last Voice Count: {v}")
    st.write(f"• Last PDF Count: {p}")
    st.info("💡 Tip: Ask 1 doubt in AutoScientist Mode daily to keep streak alive!")

    st.divider()

    # --- Reset ---
    col_a, col_b = st.columns(2)
with col_a:
        if st.button("🔄 Reset Dashboard"):
            st.session_state["doubt_count"] = 0
            st.session_state["voice_count"] = 0
            st.session_state["pdf_count"] = 0
            st.session_state["streak"] = 1
            st.rerun()
with col_b:
        if st.button("📄 Download Progress Report"):
            st.success("Use PDF Tab to download full notes + this progress!")      st.write(ask_adaption(f"AR Tutor: Student pointed camera at FE notes about {ar_topic}. Explain topic, 1 definition, 1 formula, 1 exam tip. Simple {lang}."))
                 st.write("")

st.markdown("---")
st.write("Built by DsSaniya | Powered by Adaption - qwen3.5-397b | MU NEP 2020 Sem 1 + Sem 2 | FE Helper")
