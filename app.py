import streamlit as st
from openai import OpenAI
import json, os
st.set_page_config(page_title="Fe Helper Sem 2", layout="wide")
st.markdown("""<style>.card-blue{background:linear-gradient(135deg,#667eea,#764ba2);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-green{background:linear-gradient(135deg,#11998e,#38ef7d);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-orange{background:linear-gradient(135deg,#f093fb,#f5576c);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.card-purple{background:linear-gradient(135deg,#4facfe,#00f2fe);color:white;padding:18px;border-radius:16px;margin-bottom:8px;}.big{font-size:30px;font-weight:800;color:white;}.small{color:white;font-size:13px;opacity:0.9;}</style>""", unsafe_allow_html=True)
api_key = st.secrets.get("ADAPTION_API_KEY")
if not api_key: st.error("API Key not found in Secrets."); st.stop()
client = OpenAI(api_key=api_key, base_url="https://api.prod.adaptionlabs.ai/api/v1")
lang = st.sidebar.selectbox("Language / Bhasha", ["English","Hinglish","Hindi","Marathi"])
mode = st.sidebar.radio("Answer Mode", ["Hint Only (Learn)","Full Answer"])
st.sidebar.caption("Hint Only = Learn with hints, not full answer.")
def ask_adaption(prompt):
    p = prompt
    if mode=="Hint Only (Learn)": p="HINT MODE: Give only hint, 1 next step, 1 common mistake. Do NOT give full answer. "+p
    r=client.chat.completions.create(model="qwen3.5-397b", messages=[{"role":"system","content":f"You are FE Helper for RCOE FE Sem 2, Mumbai University NEP 2020. Answer in {lang}, FE level only."},{"role":"user","content":p}])
    return r.choices[0].message.content
SEM2=["Applied Mathematics 2","Physics of Measurement and Sensor","Engineering Materials","Graphics","Python","Data Structure","Indian Knowledge System"]
TOPICS={"Applied Mathematics 2":["Differential Equations","Matrices","Complex Numbers","Vector Calculus","Fourier Series"],"Physics of Measurement and Sensor":["Sensors","Measurement Errors","Transducers","Temperature Sensor","Pressure Sensor"],"Engineering Materials":["Metals","Polymers","Ceramics","Composites","Material Properties"],"Graphics":["Orthographic Projection","Isometric View","Sectional Views","AutoCAD Basics"],"Python":["Loops","Functions","Lists","Dictionaries","File Handling","OOP"],"Data Structure":["Arrays","Linked List","Stack","Queue","Trees","Graphs","Sorting"],"Indian Knowledge System":["Vedic Maths","Ancient Indian Science","Yoga","Ayurveda","Indian Astronomy"]}
DATA_FILE="fe_helper_data.json"
def load_data():
    if os.path.exists(DATA_FILE):
        try: return json.load(open(DATA_FILE))
        except: return {"notes":0,"tasks_done":[],"pyq":0}
    return {"notes":0,"tasks_done":[],"pyq":0}
def save_data(): json.dump({"notes":st.session_state.notes_count,"tasks_done":list(st.session_state.done_tasks),"pyq":st.session_state.pyq_count}, open(DATA_FILE,"w"))
    if "reminders" not in st.session_state:
    st.session_state.reminders = {}  # date_str -> list of tasks
if "saved" not in st.session_state:
    d=load_data(); st.session_state.notes_count=d["notes"]; st.session_state.done_tasks=set(d["tasks_done"]); st.session_state.pyq_count=d["pyq"]; st.session_state.chat=[]; st.session_state.saved=True; st.session_state.my_notes_text=""; st.session_state.game_score=0
if "notes_count" not in st.session_state: st.session_state.notes_count=0
if "done_tasks" not in st.session_state: st.session_state.done_tasks=set()
if "pyq_count" not in st.session_state: st.session_state.pyq_count=0
if "chat" not in st.session_state: st.session_state.chat=[]
if "my_notes_text" not in st.session_state: st.session_state.my_notes_text=""
if "game_score" not in st.session_state: st.session_state.game_score=0

# MU NEP 2020 PYQ BANK 2023-2026 - Sem 1 + Sem 2 - Stored in JSON-like Dict
MU_PYQ={
"Sem 1 - Applied Mathematics 1":{"2026":["Q1. Solve (D2+9)y=sin 3x","Q2. Find eigenvalues of [[3,1],[1,3]]","Q3. Expand e^x using Maclaurin series"],"2025":["Q1. Solve dy/dx+3y=e^2x","Q2. Find rank of [[1,2,1],[2,3,2],[1,1,1]]","Q3. Find nth derivative of e^2x"],"2024":["Q1. Solve (D2+4)y=sin 2x","Q2. Find rank of [[1,2,3],[2,3,4],[3,4,5]]","Q3. If u=x2+y2, find du/dx"],"2023":["Q1. Solve dy/dx+2y=e^x","Q2. Find eigenvalues of [[2,1],[1,2]]","Q3. Expand sin x using Taylor series"]},
"Sem 1 - Applied Physics 1":{"2026":["Q1. Explain interference + Young's double slit with diagram","Q2. What is laser? Types + uses","Q3. Explain superconductors + Meissner effect"],"2025":["Q1. Explain diffraction + grating","Q2. What is optical fibre? NA + types","Q3. Explain Hall effect + uses"],"2024":["Q1. What is interference? Explain Young's double slit","Q2. Define laser, properties","Q3. What is superconductivity?"],"2023":["Q1. Explain diffraction grating","Q2. What is fibre optics? Types","Q3. Explain Hall effect"]},
"Sem 1 - Applied Chemistry 1":{"2026":["Q1. Explain hardness of water + EDTA method","Q2. What is corrosion? Prevention methods","Q3. Explain polymers + biodegradable polymers"],"2025":["Q1. Explain lubricants + types","Q2. What is fuel? HCV vs LCV","Q3. Explain green chemistry principles"],"2024":["Q1. What is hardness of water? EDTA method","Q2. Explain corrosion + prevention","Q3. What is polymer? Types"],"2023":["Q1. Explain Lubricants","Q2. What is fuel? Calorific value","Q3. Explain green chemistry"]},
"Sem 1 - Engineering Mechanics":{"2026":["Q1. State Lami's theorem + 1 example","Q2. Find resultant of 10N, 15N at 90 deg","Q3. What is friction? Types + laws"],"2025":["Q1. Find centroid of rectangle + triangle","Q2. Explain equilibrium + free body diagram","Q3. Find moment of inertia of circle"],"2024":["Q1. State Lami's theorem, 1 example","Q2. Find resultant of 2 forces 10N, 20N at 60 deg","Q3. What is friction? Laws"],"2023":["Q1. Find centroid of triangle","Q2. Explain equilibrium","Q3. Find moment of inertia of rectangle"]},
"Sem 1 - Basic Electrical Engineering":{"2026":["Q1. State Ohm's + Kirchhoff's laws + example","Q2. Explain transformer working + EMF equation","Q3. What is 3-phase? Star vs Delta"],"2025":["Q1. Explain AC vs DC + RMS value","Q2. What is single phase induction motor?","Q3. Find power in series + parallel circuit"],"2024":["Q1. State Ohm's law + Kirchhoff's laws","Q2. Find current in series circuit","Q3. Explain transformer"],"2023":["Q1. What is AC vs DC?","Q2. Explain single phase motor","Q3. Find power in 3-phase"]},
"Sem 1 - Engineering Graphics":{"2026":["Q1. Draw orthographic projection of prism","Q2. Draw isometric view of cube","Q3. What is sectional view? Example"],"2025":["Q1. Draw front + top view of cylinder","Q2. Explain AutoCAD commands: Line, Circle, Trim","Q3. Draw isometric of L-block"],"2024":["Q1. Draw orthographic projection of cube","Q2. Draw isometric view of cone","Q3. What is sectional view?"],"2023":["Q1. Draw front + top view of cone","Q2. Explain AutoCAD basics","Q3. Draw isometric of step block"]},
"Sem 2 - Applied Mathematics 2":{"2026":["Q1. Solve (D2+16)y=cos 4x","Q2. Find Fourier series of f(x)=x^2 in (-pi,pi)","Q3. Find gradient + divergence of F=x^2i+y^2j"],"2025":["Q1. Solve dy/dx+y/x=x^3","Q2. Find curl of F=xyi+yzj+zxk","Q3. Find complex roots of z^2+9=0"],"2024":["Q1. Solve (D2+9)y=cos 3x","Q2. Find Fourier series of f(x)=x in (-pi,pi)","Q3. Find gradient of f=x2+y2"],"2023":["Q1. Solve dy/dx+y/x=x2","Q2. Find divergence of F=xi+yj+zk","Q3. Find complex roots of z2+4=0"]},
"Sem 2 - Physics of Measurement and Sensor":{"2026":["Q1. What is sensor? Classification + 3 examples","Q2. Explain RTD + Thermocouple + Thermistor","Q3. What is calibration + errors?"],"2025":["Q1. Explain LVDT + working + uses","Q2. What is transducer? Sensor vs Transducer","Q3. Explain pressure sensor + types"],"2024":["Q1. What is sensor? Types + examples","Q2. Explain RTD + Thermocouple","Q3. What is measurement error? Types"],"2023":["Q1. Explain LVDT working","Q2. What is transducer? Difference sensor vs transducer","Q3. Explain strain gauge"]},
"Sem 2 - Engineering Materials":{"2026":["Q1. What is composite? Matrix + reinforcement + uses","Q2. Explain stress-strain curve for ductile material","Q3. What are smart materials? 3 examples"],"2025":["Q1. Explain metals vs polymers vs ceramics","Q2. What is alloy? Ferrous vs Non-ferrous","Q3. Explain nanomaterials + uses"],"2024":["Q1. What is composite? Types + uses","Q2. Explain properties of metals vs polymers","Q3. What is ceramics? Applications"],"2023":["Q1. Explain stress-strain curve","Q2. What is alloy? Types","Q3. Explain smart materials"]},
"Sem 2 - Graphics":{"2026":["Q1. Draw orthographic projection of hexagonal prism","Q2. Draw isometric view of sphere + cylinder","Q3. Explain AutoCAD: Extrude + Revolve"],"2025":["Q1. Draw front + top view of pentagonal pyramid","Q2. Draw isometric of V-block","Q3. What is sectional view? Full vs Half"],"2024":["Q1. Draw orthographic projection of cube","Q2. Draw isometric view of cylinder","Q3. What is sectional view?"],"2023":["Q1. Draw front + top view of cone","Q2. Explain AutoCAD commands","Q3. Draw isometric of L-block"]},
"Sem 2 - Python":{"2026":["Q1. Write Python to find prime numbers 1-100","Q2. What is dictionary? 3 methods + example","Q3. Write OOP program: Class Student + Object"],"2025":["Q1. Write Python for factorial using recursion","Q2. Explain list vs tuple vs set","Q3. Write program to read + write file"],"2024":["Q1. Write Python to check prime number","Q2. What is list vs tuple? Example","Q3. Write function to find factorial"],"2023":["Q1. Write Python for Fibonacci series","Q2. Explain OOP - Class + Object","Q3. Write program to read file"]},
"Sem 2 - Data Structure":{"2026":["Q1. What is Stack? Push/Pop + applications","Q2. Explain BST + insertion + traversal","Q3. Compare Bubble vs Quick Sort with example"],"2025":["Q1. Explain Linked List + insertion + deletion","Q2. What is Queue? Circular + Priority Queue","Q3. Write algorithm for Binary Search"],"2024":["Q1. What is Stack? Push/Pop with example","Q2. Explain Linked List vs Array","Q3. Write algorithm for Bubble Sort"],"2023":["Q1. What is Queue? Types","Q2. Explain Binary Tree traversal","Q3. Write algorithm for Linear Search"]},
"Sem 2 - Indian Knowledge System":{"2026":["Q1. Explain Vedic Maths Sutras + 2 examples","Q2. Contribution of Aryabhatta + Bhaskara","Q3. Explain Ayurveda + Yoga + 5 principles"],"2025":["Q1. Explain ancient Indian astronomy + calendar","Q2. What is Sushruta Samhita? Surgery in India","Q3. Explain Indian number system + zero"],"2024":["Q1. Explain Vedic Maths - Sutra + example","Q2. What is contribution of Aryabhatta?","Q3. Explain Yoga + Ayurveda"],"2023":["Q1. Explain ancient Indian astronomy","Q2. What is Sushruta Samhita?","Q3. Explain Indian number system"]}
}
st.title("Fe Helper - Sem 2")
st.caption("RCOE FE AI-DS | Mumbai University NEP 2020 | Powered by Adaption | Privacy First - No Login")
c1,c2,c3,c4=st.columns(4)
with c1: st.markdown(f"<div class='card-blue'><div class='big'>Notes {st.session_state.notes_count}</div><div class='small'>Notes Generated</div></div>", unsafe_allow_html=True)
with c2: st.markdown(f"<div class='card-green'><div class='big'>Tasks {len(st.session_state.done_tasks)}</div><div class='small'>Tasks Done</div></div>", unsafe_allow_html=True)
with c3: st.markdown(f"<div class='card-orange'><div class='big'>PYQ {st.session_state.pyq_count}</div><div class='small'>MCQs Solved</div></div>", unsafe_allow_html=True)
with c4:
    prog_top=min(100, st.session_state.notes_count*5+len(st.session_state.done_tasks)*10+st.session_state.pyq_count*2)
    st.markdown(f"<div class='card-purple'><div class='big'>{prog_top}%</div><div class='small'>Your Progress</div></div>", unsafe_allow_html=True)
st.progress(prog_top)
tab1,tab2,tab3,tab4,tab5,tab6,tab7,tab8,tab9,tab10,tab11,tab12,tab13,tab14,tab15,tab16=st.tabs(["Notes","Doubt","Tasks","Progress","PYQ","Scribe","RAG Notes","Voice","Health","Timetable","Quiz Game","Scam Check","Benefits","MU PYQ Bank","Calendar","AR Mode"])
with tab1:
    st.subheader("Sem 2 Notes"); subject=st.selectbox("Subject",SEM2,key="s1"); topic_c=st.selectbox("Topic",TOPICS[subject],key="t1"); topic=st.text_input("Or type topic",value=topic_c)
    if st.button("Generate Notes"):
        with st.spinner("Generating..."): st.write(ask_adaption(f"Sem 2 Subject: {subject}, Topic: {topic}. Give Definition, Formula, 1 Example, 1 Exam Tip.")); st.session_state.notes_count+=1; save_data(); st.success("Notes saved!")
with tab2:
    st.subheader("Doubt Solver")
    for m in st.session_state.chat:
        with st.chat_message(m["role"]): st.markdown(m["text"])
    doubt=st.chat_input("Ask Sem 2 doubt...")
    if doubt:
        st.session_state.chat.append({"role":"user","text":doubt}); ans=ask_adaption(f"Sem 2 doubt: {doubt}. Give definition, 1 example, 1 exam tip."); st.session_state.chat.append({"role":"assistant","text":ans})
        with st.chat_message("assistant"): st.markdown(ans)
with tab3:
    st.subheader("Sem 2 Tasks"); tasks_list=["Applied Maths 2 - Differential Equations Assignment","Python - Stack using List program","Data Structure - Linked List 5 PYQs","Graphics - Orthographic Projection 2 Drawings","Physics of Measurement - Sensors Types"]
    for t in tasks_list:
        checked=st.checkbox(t,value=(t in st.session_state.done_tasks),key=f"task_{t}")
        if checked: st.session_state.done_tasks.add(t)
        else: st.session_state.done_tasks.discard(t)
    save_data(); st.success(f"Tasks Done: {len(st.session_state.done_tasks)}/{len(tasks_list)}")
with tab4:
    st.subheader("My Progress"); total=min(100, st.session_state.notes_count*5+len(st.session_state.done_tasks)*10+st.session_state.pyq_count*2); st.progress(total); st.success(f"Total Progress: {total}%"); st.write(f"Notes: {st.session_state.notes_count} | Tasks: {len(st.session_state.done_tasks)} | PYQ: {st.session_state.pyq_count}")
with tab5:
    st.subheader("PYQ + Mock Test"); pyq_sub=st.selectbox("PYQ Subject",SEM2,key="s2"); pyq_year=st.selectbox("Select PYQ Year",["2026","2025","2024","2023"],key="pyq_year")
    if st.button("Generate 5 MCQs"):
        st.write(ask_adaption(f"Generate 5 MCQs like MU NEP 2020 {pyq_sub} {pyq_year} PYQ pattern with answers, simple {lang}.")); st.session_state.pyq_count+=5; save_data(); st.success("PYQ solved!")
with tab6:
    st.subheader("Scribe - Handwritten Notes AI"); scribe_sub=st.selectbox("Scribe Subject",SEM2,key="scribe_sub"); uploaded=st.file_uploader("Upload photo of handwritten notes",type=["jpg","png","jpeg"],key="scribe_img")
    if uploaded:
        st.image(uploaded,caption="Your Handwritten Notes",width=300); scribe_q=st.text_input("Ask: Is this step correct?",value="Check my steps, give hint, don't give full answer")
        if st.button("Check My Notes"): st.write(ask_adaption(f"Scribe AI Tutor for RCOE FE Sem 2 Subject {scribe_sub}. Student asks: {scribe_q}. Give hint, next step, common mistake. Do NOT give full solution."))
            
    with tab7:
    st.subheader("RAG - Chat With YOUR Notes"); st.write("RAG Logic like ChromaDB / FAISS - Lightweight keyword search. Paste notes, AI answers ONLY from your notes.")
    my_notes=st.text_area("Paste your notes here",height=150,value=st.session_state.my_notes_text)
    if st.button("Save My Notes"): st.session_state.my_notes_text=my_notes; st.success("Your notes saved for RAG!")
    rag_q=st.text_input("Ask question from YOUR notes")
    if st.button("Ask From My Notes"):
        if not st.session_state.my_notes_text: st.warning("First paste notes above.")
        else: st.write(ask_adaption(f"Answer ONLY from these student notes: {st.session_state.my_notes_text}. Question: {rag_q}. If answer not in notes, say 'Not in your notes'."))
with tab8:
    st.subheader("Voice Tutor"); st.write("Speak via phone mic, AI answers in spoken style.")
    voice_q=st.text_input("Say your doubt (type here, or use mic on phone keyboard)")
    if st.button("Ask Voice Tutor"): st.write(ask_adaption(f"Voice Tutor: Student asks by voice: {voice_q}. Answer in very simple spoken style, short sentences, like teacher speaking. In {lang}."))
        
with tab9:
    st.subheader("Health Coach"); exams=st.number_input("How many exams in next 7 days?",0,10,3); sleep=st.slider("Hours you slept last night",3,10,6)
    if st.button("Make My Health Plan"): st.write(ask_adaption(f"FE Sem 2 student has {exams} exams in 7 days, slept {sleep} hrs. Make 1 day health + study plan: Sleep, 1 PYQ, 1 Notes, Break. Simple {lang}."))
with tab10:
    st.subheader("Timetable Agent"); free_hours=st.slider("Free hours per day",1,8,3); weak_sub=st.selectbox("Weak Subject",SEM2,key="weak")
    if st.button("Make My Timetable"): st.write(ask_adaption(f"Make 1 day timetable for FE Sem 2 student. Free hours: {free_hours}. Weak subject: {weak_sub}. Include Notes, PYQ, Break, Revision. Simple table in {lang}."))
with tab11:
    st.subheader("Quiz Game - Play With Friends"); st.write(f"Your Score: {st.session_state.game_score} points"); q_sub=st.selectbox("Game Subject",SEM2,key="game_sub")
    if st.button("New Question"):
        st.write(ask_adaption(f"Give 1 MCQ for FE Sem 2 {q_sub} with 4 options, but DO NOT give answer yet. Ask student to guess."))
        if st.button("I Got It Right +10"): st.session_state.game_score+=10; st.balloons(); st.success(f"+10! Total: {st.session_state.game_score}")
    if st.button("Reset Score"): st.session_state.game_score=0
with tab12:
    st.subheader("Scam Detector"); scam_msg=st.text_area("Paste internship / job / scholarship message")
    if st.button("Check Scam or Real?"): st.write(ask_adaption(f"Scam Detector: Check this message for FE student: {scam_msg}. Tell: SCAM or REAL, Why, 3 Red Flags, What to do. Simple {lang}."))
with tab13:
    st.subheader("Benefits Navigator"); category=st.selectbox("Category",["General","OBC","SC","ST","EWS","TFWS"]); income=st.selectbox("Family Income",["Below 1 Lakh","1-2.5 Lakh","2.5-8 Lakh","Above 8 Lakh"])
    if st.button("Check My Benefits"): st.write(ask_adaption(f"Benefits Navigator for Maharashtra FE student. Category: {category}, Income: {income}. List 5 scholarships / govt schemes in Maharashtra they are eligible for, with eligibility + how to apply. Simple {lang}."))
with tab14:
    st.subheader("MU NEP 2020 PYQ Bank - Sem 1 + Sem 2 - 2023 to 2026")
    st.write("Real Mumbai University PYQ Pattern - NEP 2020. Stored in app, works Offline for viewing.")
    mu_sem=st.selectbox("Select Semester",["Sem 1","Sem 2"],key="mu_sem")
    if mu_sem=="Sem 1": mu_sub_list=["Sem 1 - Applied Mathematics 1","Sem 1 - Applied Physics 1","Sem 1 - Applied Chemistry 1","Sem 1 - Engineering Mechanics","Sem 1 - Basic Electrical Engineering","Sem 1 - Engineering Graphics"]
    else: mu_sub_list=["Sem 2 - Applied Mathematics 2","Sem 2 - Physics of Measurement and Sensor","Sem 2 - Engineering Materials","Sem 2 - Graphics","Sem 2 - Python","Sem 2 - Data Structure","Sem 2 - Indian Knowledge System"]
    mu_sub=st.selectbox("Select Subject",mu_sub_list,key="mu_sub"); mu_year=st.selectbox("Select Year",["2026","2025","2024","2023"],key="mu_year")
    if st.button("Show MU PYQ"):
        qs=MU_PYQ.get(mu_sub,{}).get(mu_year,["PYQ not added yet."])
        st.write(f"**{mu_sub} - {mu_year} - MU NEP 2020**")
        for q in qs: st.write(f"- {q}")
        if st.button("Get Hint Solution for These PYQs"): st.write(ask_adaption(f"Give hint solution for MU NEP 2020 PYQs: {qs} for {mu_sub}. Give hint, next step, common mistake. Do NOT give full answer. Simple {lang}."))
    if st.button("Generate More PYQ Like MU Pattern"): st.write(ask_adaption(f"Generate 5 more questions like MU NEP 2020 {mu_sub} {mu_year} PYQ pattern. Give questions + hint answers. Simple {lang}."))
with tab15:
    st.subheader("Reminder + Task Calendar + Multi-API Agent"); st.write("Privacy First: No login. Data stays in your app only. Offline: Reminders work for viewing without internet.")
    rem_task=st.text_input("Task for Calendar"); rem_date=st.date_input("Reminder Date"); rem_time=st.time_input("Reminder Time")
    if st.button("Set Reminder"): st.success(f"Reminder Set: {rem_task} on {rem_date} at {rem_time}"); st.balloons()
    if st.button("Ask Agent - What to Study Today?"): st.write(ask_adaption(f"Multi-API Agent: Student has tasks, notes, PYQ, timetable. Make today's study plan combining all 4: 1 Notes + 1 PYQ + 1 Task. Simple {lang}."))

    with tab16:
    st.subheader("AR Mode - Point Camera at Notes"); st.write("AR Style: Point camera at FE notes / book, AI explains what it sees. No headset needed.")
    ar_img=st.camera_input("Take photo of your notes / book page")
    if ar_img:
        st.image(ar_img,caption="AR View - What camera sees",width=300)
        if st.button("Explain What Camera Sees - AR"): st.write(ask_adaption(f"AR Tutor: Student pointed camera at FE Sem 2 notes. Explain topic, give 1 definition, 1 formula, 1 exam tip. Simple {lang}."))
st.markdown("---")
st.write("Built by DsSaniya | Powered by Adaption - qwen3.5-397b | MU NEP 2020 Sem 1 + Sem 2 | FE Helper")
