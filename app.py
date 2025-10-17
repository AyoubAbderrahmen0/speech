import streamlit as st
import speech_recognition as sr
import threading
import time

recognizer = sr.Recognizer()
mic = sr.Microphone()

if 'text_list' not in st.session_state:
    st.session_state.text_list = []

recording_event = threading.Event()
pause_event = threading.Event()

def record_loop(text_list):
    recording_event.set()
    while recording_event.is_set():
        if pause_event.is_set():
            time.sleep(0.1)
            continue
        with mic as source:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            try:
                text = recognizer.recognize_google(audio, language="fr-FR")
                text_list.append(text + " ")
            except:
                text_list.append("[… incompris …] ")

st.title("🎤 Reconnaissance Vocale")
st.text_area("Transcription", value="".join(st.session_state.text_list), height=300)

col1, col2 = st.columns(2)
with col1:
    if st.button("▶️ Démarrer") and not recording_event.is_set():
        t = threading.Thread(target=record_loop, args=(st.session_state.text_list,), daemon=True)
        t.start()

with col2:
    if st.button("⏹️ Stop"):
        recording_event.clear()
        pause_event.clear()
