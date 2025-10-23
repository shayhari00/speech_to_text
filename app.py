import streamlit as st
import tempfile
import os
from stt_utils import transcribe_live, transcribe_file
from tts_utils import speak_text


st.set_page_config(page_title="Speech ↔ Text App", page_icon="🎙", layout="centered")

st.title("🎙 Speech-to-Text System")
st.write("Convert your speech or audio files into text using Google STT.")

# Sidebar Navigation
mode = st.sidebar.radio("Choose Mode", ["Live Mic", "Upload File"])

if mode == "Live Mic":
    st.subheader("🎤 Live Speech Recognition")
    if st.button("Start Listening"):
        st.info("Listening... Please speak now.")
        text = transcribe_live()
        st.success(f"Transcribed: {text}")
        if st.checkbox("🔊 Speak back result"):
            speak_text(text)

elif mode == "Upload File":
    st.subheader("📂 Audio File Upload")
    uploaded_file = st.file_uploader("Upload an audio file (wav/mp3)", type=["wav", "mp3"])
    if uploaded_file is not None:
        # Save temp file
        temp_path = os.path.join(tempfile.gettempdir(), uploaded_file.name)
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.info("Processing file...")
        text = transcribe_file(temp_path)
        st.success(f"📝 Transcription: {text}")

        if st.checkbox("🔊 Speak back result"):
            speak_text(text)
