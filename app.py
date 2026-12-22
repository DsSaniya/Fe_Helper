import streamlit as st
from openai import OpenAI
import json
import os

st.set_page_config(page_title="Fe Helper Sem 2", layout="wide")
st.markdown("""
<style>
.card {background: white; padding: 15px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); margin-bottom: 10px;}
.big {font-size: 28px; font-weight: 800;}
.small {color: #666; font-size: 13px;}
</style>
""", unsafe_allow_html=True)

api_key = st.secrets.get("ADAPTION_API_KEY")
if not api_key:
    st.error("API Key not found in Secrets. Add ADAPTION_API_KEY in Streamlit Secrets.")
    st.stop()
client = OpenAI(api_key=api_key, base_url="https://api.prod.adaptionlabs.ai/api/v1")

lang = st.sidebar.selectbox("Language / Bhasha", ["English", "Hinglish", "Hindi", "Marathi"])
mode = st.sidebar.radio("Answer Mode", ["Hint Only (Learn)", "Full Answer"])
st.sidebar.caption("Hint Only = ETH Scribe style. Hint, not full answer.")

def ask_adaption(prompt):
    p = prompt
    if mode == "Hint Only (Learn)":
        p = "HINT MODE: Give only hint, 1 next step, 1 common mistake. Do NOT give full answer. " + p
    response = client.chat.completions.create(
        model="qwen3.5-397b",
        messages=[
            {"role": "system", "content": f"You are FE Helper for RCOE FE Sem 2. Answer in {lang}, FE level only."},
            {"role": "user", "content": p}
        ]
    )
    return response.choices[0].message.content

SEM2 = ["Applied Mathematics 2","Physics of Measurement and Sensor","Engineering Materials","Graphics","Python","Data Structure","Indian Knowledge System"]
TOPICS = {
    "Applied Mathematics 2": ["Differential Equations","Matrices","Complex Numbers","Vector Calculus","Fourier Series"],
    "Physics of Measurement and Sensor": ["Sensors","Measurement Errors","Transducers","Temperature Sensor","Pressure Sensor"],
    "Engineering Materials": ["Metals","Polymers","Ceramics","Composites","Material Properties"],
    "Graphics": ["Orthographic Projection","Isometric View","Sectional Views","AutoCAD Basics"],
    "Python": ["Loops","Functions","Lists","Dictionaries","File Handling","OOP"],
    "Data Structure": ["Arrays","Linked List","Stack","Queue","Trees","Graphs","Sorting"],
    "Indian Knowledge System": ["Vedic Maths","Ancient Indian Science","Yoga","Ayurveda","Indian Astronomy"]
}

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

if "saved" not in st.session_state:
    d = load_data()
    st.session_state.notes_count = d["notes"]
    st.session_state.done_tasks = set(d["tasks_done"])
    st.session_state.pyq_count = d["pyq"]
    st.session_state.chat = []
    st.session_state.saved = True
if "notes_count" not in st.session_state:
    st.session_state.notes_count = 0
if "done_tasks" not in st.session_state:
    st.session_state.done_tasks = set()
if "pyq_count" not in st.session_state:
    st.session_state.pyq_count = 0
if "chat" not in st.session_state:
    st.session_state.chat = []
    st.title("Fe Helper - Sem 2")
st.caption("Powered by Adaption | RCOE FE AI-DS | Dashboard | JSON Saved")

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"<div class='card'><div class='big'>Notes {st.session_state.notes_count}</div><div class='small'>Notes Generated</div></div>", unsafe_allow_html=True)
with c2:
    st.markdown(f"<div class='card'><div class='big'>Tasks {len(st.session_state.done_tasks)}</div><div class='small'>Tasks Done</div></div>", unsafe_allow_html=True)
with c3:
    st.markdown(f"<div class='card'><div class='big'>PYQ {st.session_state.pyq_count}</div><div class='small'>PYQ MCQs Solved</div></div>", unsafe_allow_html=True)
with c4:
    prog_top = min(100, st.session_state.notes_count*5 + len(st.session_state.done_tasks)*10 + st.session_state.pyq_count*2)
    st.markdown(f"<div class='card'><div class='big'>{prog_top}%</div><div class='small'>Auto Progress</div></div>", unsafe_allow_html=True)
st.progress(prog_top)
st.caption("Auto Progress: Based on real activity. No manual slider. JSON saves it permanently.")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Notes", "Doubt Solver", "Tasks", "Progress", "PYQ", "Scribe"])

with tab1:
    st.subheader("Sem 2 Notes")
    subject = st.selectbox("Subject", SEM2, key="s1")
    topic_c = st.selectbox("Topic", TOPICS[subject], key="t1")
    topic = st.text_input("Or type topic", value=topic_c)
    if st.button("Generate Notes"):
        prompt = f"Sem 2 Subject: {subject}, Topic: {topic}. Give Definition, Formula, 1 Example, 1 Exam Tip."
        with st.spinner("Generating..."):
            st.write(ask_adaption(prompt))
            st.session_state.notes_count += 1
            save_data()
            st.success("Notes saved! Progress increased automatically. JSON saved.")

with tab2:
    st.subheader("Doubt Solver")
    st.info(f"Mode: {mode} | Language: {lang} - Change in left sidebar.")
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["text"])
    doubt = st.chat_input("Ask Sem 2 doubt...")
    if doubt:
        st.session_state.chat.append({"role": "user", "text": doubt})
        ans = ask_adaption(f"Sem 2 doubt: {doubt}. Give definition, 1 example, 1 exam tip.")
        st.session_state.chat.append({"role": "assistant", "text": ans})
        with st.chat_message("assistant"):
            st.markdown(ans)

with tab3:
    st.subheader("Sem 2 Tasks - Tick to Complete")
    tasks_list = ["Applied Maths 2 - Differential Equations Assignment","Python - Stack using List program","Data Structure - Linked List 5 PYQs","Graphics - Orthographic Projection 2 Drawings","Physics of Measurement - Sensors Types"]
    for t in tasks_list:
        checked = st.checkbox(t, value=(t in st.session_state.done_tasks), key=f"task_{t}")
        if checked:
            st.session_state.done_tasks.add(t)
        else:
            st.session_state.done_tasks.discard(t)
    save_data()
    st.success(f"Tasks Done: {len(st.session_state.done_tasks)}/{len(tasks_list)} - Progress auto updated! JSON saved.")
    new_task = st.text_input("Add your Task")
    if st.button("Add Task"):
        if new_task:
            st.success(f"Task Added: {new_task}")

with tab4:
    st.subheader("My Sem 2 Progress - AUTO, No Slider, JSON Saved")
    st.write(f"Notes: {st.session_state.notes_count} x 5%")
    st.write(f"Tasks: {len(st.session_state.done_tasks)} done x 10%")
    st.write(f"PYQ: {st.session_state.pyq_count} MCQs x 2%")
    total = min(100, st.session_state.notes_count*5 + len(st.session_state.done_tasks)*10 + st.session_state.pyq_count*2)
    st.progress(total)
    st.success(f"Total Auto Progress: {total}% - Saved in JSON, will not disappear on refresh.")

with tab5:
    st.subheader("PYQ + Mock Test")
    pyq_sub = st.selectbox("PYQ Subject", SEM2, key="s2")
    if st.button("Generate 5 MCQs"):
        prompt = f"Generate 5 MCQs for RCOE FE Sem 2 {pyq_sub} with answers, simple {lang}."
        st.write(ask_adaption(prompt))
        st.session_state.pyq_count += 5
        save_data()
        st.success("PYQ solved! Progress increased. JSON saved.")

with tab6:
    st.subheader("Scribe - ETH Zurich Style - Handwritten Notes AI")
    st.write("Upload handwritten Sem 2 notes photo, AI gives hint, not full answer.")
    scribe_sub = st.selectbox("Scribe Subject", SEM2, key="scribe_sub")
    uploaded = st.file_uploader("Upload photo of handwritten notes", type=["jpg","png","jpeg"], key="scribe_img")
    if uploaded:
        st.image(uploaded, caption="Your Handwritten Notes", width=300)
        scribe_q = st.text_input("Ask: Is this step correct?", value="Check my steps, give hint, don't give full answer")
        if st.button("Check My Notes - Scribe"):
            prompt = f"Scribe AI Tutor for RCOE FE Sem 2 Subject {scribe_sub}. Student asks: {scribe_q}. Give hint, next step, common mistake. Do NOT give full solution."
            st.write(ask_adaption(prompt))

st.markdown("---")
st.write("Built by DsSaniya | Powered by Adaption - qwen3.5-397b | FE Helper Sem 2")
