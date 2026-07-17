import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Story Generator", page_icon="📖")

st.title("📖 AI Story Generator")
st.write("Enter a topic and let AI create a unique story.")

topic = st.text_input("Story Topic")

length = st.selectbox(
    "Story Length",
    ["Short", "Medium", "Long"]
)

if st.button("Generate Story"):

    if topic == "":
        st.warning("Please enter a topic.")
    else:

        prompt = f"""
        Write a {length.lower()} and interesting story about {topic}.
        Use simple English.
        Give the story a title.
        End with a moral.
        """

        with st.spinner("Generating Story..."):
            response = model.generate_content(prompt)

        st.subheader("Generated Story")
        st.write(response.text)