import streamlit as st
from deep_translator import GoogleTranslator

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# -------------------- Sidebar --------------------
st.sidebar.title("📌 Project Information")
st.sidebar.write("### AI Language Translator")
st.sidebar.write("**Internship:** CodeAlpha AI Internship")
st.sidebar.write("**Developer:** Apoorva Ankalagi")
st.sidebar.write("**Technology Used:**")
st.sidebar.write("- Python")
st.sidebar.write("- Streamlit")
st.sidebar.write("- Deep Translator")

st.sidebar.markdown("---")
st.sidebar.info("Translate text instantly into multiple languages.")

# -------------------- Main Heading --------------------
st.title("🌍 AI Language Translator")
st.subheader("CodeAlpha Artificial Intelligence Internship")
st.write("Translate text instantly between multiple languages using Artificial Intelligence.")

st.markdown("---")

# -------------------- Language Dictionary --------------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

# -------------------- Input --------------------
text = st.text_area(
    "📝 Enter text to translate",
    height=150,
    placeholder="Type your text here..."
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("🌐 Source Language", list(languages.keys()))

with col2:
    target = st.selectbox("🌎 Target Language", list(languages.keys()))

# -------------------- Translate --------------------
if st.button("🚀 Translate", use_container_width=True):

    if text.strip():

        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.success("✅ Translation Completed Successfully!")

            st.text_area(
                "📄 Translated Text",
                translated,
                height=180
            )

        except Exception as e:
            st.error(f"❌ Translation failed: {e}")

    else:
        st.warning("⚠ Please enter some text.")

# -------------------- Footer --------------------
st.markdown("---")
st.caption("© 2026 CodeAlpha AI Internship Project | Developed by Apoorva")