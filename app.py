import streamlit as st
import cv2
import numpy as np
from PIL import Image
from utils.ocr_processor import enhance_image, extract_text
from utils.ai_processor import process_with_ai
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Page Configuration
st.set_page_config(page_title="Scribble to Digital", page_icon="📝", layout="centered")

# Configure Gemini API
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
    try:
        # Get list of models dynamically
        model_list = []
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                name = m.name.replace("models/", "")
                model_list.append(name)
        
        # Sort model_list: Flash models first, then Pro models
        # Also ensure common models are present if the list is weirdly empty
        if not model_list:
            model_list = ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-1.5-pro", "gemini-2.5-flash"]
            
        # Put Flash models at the top
        flash_models = sorted([m for m in model_list if "flash" in m.lower()], reverse=True)
        other_models = sorted([m for m in model_list if "flash" not in m.lower()])
        model_list = flash_models + other_models
        
    except Exception:
        model_list = ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-2.5-flash", "gemini-1.5-pro"]
else:
    st.sidebar.warning("⚠️ GEMINI_API_KEY not found. Set it in a .env file.")
    model_list = ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-2.5-flash", "gemini-pro"]

# Sidebar Configuration
st.sidebar.title("⚙️ Settings")

# Find a good default (Flash is best for quotas)
default_idx = 0
preferred_defaults = ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-2.5-flash"]
for pref in preferred_defaults:
    if pref in model_list:
        default_idx = model_list.index(pref)
        break

selected_model = st.sidebar.selectbox("Choose AI Model", model_list, index=default_idx)

st.sidebar.markdown(f"""
---
### 💡 Pro Tip
If you see a **429 Quota Error**, switch to a **Flash** model like `{model_list[0] if model_list else 'gemini-1.5-flash'}`. 
Currently using: **{selected_model}**
""")



# Custom Styling
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .stText {
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# UI Title
st.title("📝 Scribble to Digital")
st.markdown("### Convert messy handwritten notes into clean text & to-do lists")
st.write("Upload an image of your handwritten notes, and we'll use OCR and AI to digitize them for you.")

# Upload Image
uploaded_file = st.file_uploader("Upload notes image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    col1, col2 = st.columns(2)
    
    # Show Uploaded Image
    image = Image.open(uploaded_file)
    with col1:
        st.subheader("📸 Original")
        st.image(image, caption="Uploaded Image", use_container_width=True)

    # Convert to array
    img_array = np.array(image)

    # Enhance image
    enhanced = enhance_image(img_array)
    with col2:
        st.subheader("✨ Enhanced")
        st.image(enhanced, caption="Processed for OCR", use_container_width=True)

    # OCR Extraction
    with st.spinner("🔍 Extracting text with OCR..."):
        raw_text = extract_text(enhanced)

    with st.expander("📄 View Raw OCR Text"):
        st.text(raw_text)

    # AI Processing
    if st.button("✨ Convert to Digital"):
        if not api_key:
            st.error("Please provide a GEMINI_API_KEY to use the AI features.")
        else:
            with st.spinner(f"🤖 Processing with {selected_model}..."):
                try:
                    result = process_with_ai(raw_text, model_name=selected_model)
                    st.subheader("✅ Digital Output")
                    st.markdown(result)
                    
                    # Option to download
                    st.download_button(
                        label="📥 Download as Text",
                        data=result,
                        file_name="digitized_notes.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"{str(e)}")