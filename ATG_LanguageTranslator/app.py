import io
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered",
)
st.title("🌐 Language Translation Tool")
st.caption("AI Tech Gen Technologies Internship — Task 1")
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Marathi": "mr",
    "Tamil": "ta",
    "Kannada": "kn",
    "Gujarati": "gu",
    "Bengali": "bn",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
}
source_options = ["Auto Detect"] + list(LANGUAGES.keys())
target_options = list(LANGUAGES.keys())
col1, col2 = st.columns(2)
with col1:
    source_lang_name = st.selectbox("Source Language", source_options, index=0)
with col2:
    target_lang_name = st.selectbox("Target Language", target_options, index=1)  # Default: Hindi
input_text = st.text_area(
    "Enter text to translate:",
    height=150,
    placeholder="Type or paste your text here...",
)
if st.button("Translate", type="primary", use_container_width=True):
    if not input_text.strip():
        st.warning("Please enter some text before translating.")
    else:
        src_code = "auto" if source_lang_name == "Auto Detect" else LANGUAGES[source_lang_name]
        tgt_code = LANGUAGES[target_lang_name]
        try:
            with st.spinner("Translating..."):
                translated = GoogleTranslator(source=src_code, target=tgt_code).translate(input_text)
            st.session_state["translated_text"] = translated
            st.session_state["translated_lang"] = tgt_code
        except Exception as e:
            st.error(f"Translation failed: {e}")
if "translated_text" in st.session_state and st.session_state["translated_text"]:
    st.subheader("Translated Text")
    # st.code includes a built-in copy button in the top-right corner
    st.code(st.session_state["translated_text"], language=None)
    if st.button("🔊 Listen (Text-to-Speech)"):
        try:
            tts = gTTS(
                text=st.session_state["translated_text"],
                lang=st.session_state["translated_lang"],
            )
            audio_fp = io.BytesIO()
            tts.write_to_fp(audio_fp)
            audio_fp.seek(0)
            st.audio(audio_fp, format="audio/mp3")
        except Exception as e:
            st.warning(f"Text-to-speech is not available for this language or failed: {e}")
