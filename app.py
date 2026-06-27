import streamlit as st
import os
from groq import Groq

api_key = os.environ.get("GROQ_API_KEY", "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")
client = Groq(api_key=api_key)

st.set_page_config(page_title="AI Cover Letter Generator")
st.title("AI Cover Letter Generator")
st.write("Generate a personalized cover letter instantly using AI.")

name   = st.text_input("Your Name")
role   = st.text_input("Role you are applying for")
skills = st.text_input("Your skills (brief)")
tone   = st.selectbox("Tone", ["Professional", "Enthusiastic", "Concise", "Confident"])
jd     = st.text_area("Paste Job Description here", height=200)

if st.button("Generate Cover Letter"):
    if not jd:
        st.warning("Please paste the job description.")
    else:
        with st.spinner("Generating..."):
            prompt = f"""Write a {tone.lower()} cover letter
for {name} applying for {role}.
Background: {skills}
Job Description: {jd}
Keep it 3 short paragraphs. Sound human, not robotic."""

            msg = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}]
            )
            result = msg.choices[0].message.content
            st.subheader("Your Cover Letter")
            st.write(result)
            st.download_button("Download as .txt", result, "cover_letter.txt")