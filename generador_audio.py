import streamlit as st
from gtts import gTTS
import os

st.title("Generador de Audio (Gratis con gTTS)")

text = st.text_area("Ingrese el texto:", height=300)

language = st.selectbox(
    "Seleccione el idioma:",
    ["es", "en", "pt", "fr"]
)

if st.button("Generar Audio"):
    if text.strip():
        tts = gTTS(text=text, lang=language, slow=False)
        audio_path = "audio.mp3"
        tts.save(audio_path)

        st.success("Audio generado correctamente")

        with open(audio_path, "rb") as audio_file:
            audio_bytes = audio_file.read()
            st.audio(audio_bytes, format="audio/mp3")
    else:
        st.error("Por favor, ingrese un texto")
