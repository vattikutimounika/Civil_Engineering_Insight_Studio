import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from PIL import Image


load_dotenv()


genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


model = genai.GenerativeModel("gemini-1.5-flash")

st.title("🏗 Civil Engineering Insight Studio")

st.write("Upload a civil engineering structure image and get detailed insights.")

user_prompt = st.text_input("Enter additional description (optional):")


uploaded_file = st.file_uploader("Upload Structure Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Generate Description"):
        with st.spinner("Analyzing Structure..."):

            prompt = f"""
            Analyze this civil engineering structure and provide:
            - Type of structure
            - Materials used
            - Possible dimensions
            - Construction techniques
            - Engineering challenges
            {user_prompt}
            """

            response = model.generate_content([prompt, image])

            st.subheader("📋 Structure Analysis")
            st.write(response.text)