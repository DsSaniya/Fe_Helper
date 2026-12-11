import streamlit as st
import os
from openai import OpenAI

st.set_page_config(page_title="Fe Helper - Adaption AI")
st.title("Fe Helper - Built with Adaption AI")
st.write("Made for Build with Adaption Hack Sprint - GDG IIMT x Google")

# Get API key from Streamlit Secrets
api_key = st.secrets.get("ADAPTION_API_KEY", None)

if api_key:
    st.success("Adaption API Connected!")
else:
    st.info("Demo Mode - Add API key in Streamlit Secrets for real AI")

topic = st.text_input("Enter FE Topic (e.g., Python Loops)")

if st.button("Generate Notes"):
    if not topic:
        st.warning("Enter topic first!")
    elif not api_key:
        st.write(f"### Notes for {topic}")
        st.write(f"{topic} is important for FE AI-DS. This demo uses Adaption Custom Models structure.")
        st.write("Built with: Adaption API + Adaptive Data + AutoScientist")
    else:
        try:
            client = OpenAI(api_key=api_key, base_url="https://api.adaption.ai/v1")
            with st.spinner("Generating with Adaption..."):
                response = client.chat.completions.create(
                    model="adaption-auto",
                    messages=[{"role": "user", "content": f"Explain {topic} for FE student"}]
                )
                st.write(response.choices[0].message.content)
        except Exception as e:
            st.error(f"Error: {e}")

st.markdown("---")
st.write("Built by DsSaniya | $500 credits via GDG referral | Adaption AI")
