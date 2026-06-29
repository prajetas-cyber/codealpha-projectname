import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Language Translation Tool")

text = st.text_area("Enter text")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

source = st.selectbox("Source Language", languages.keys())
target = st.selectbox("Target Language", languages.keys())

if st.button("Translate"):
    if text:
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)
        st.success("Translated Text:")
        st.write(translated)
    else:
        st.warning("Please enter some text.")