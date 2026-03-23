import base64
import streamlit as st
from sentiment import analyze_sentiment
from gtts import gTTS
from io import BytesIO

st.title("ReviewBot - Amazon Review Sentiment Analyzer")
user_input = st.text_area("Enter a review")

def show_sentiment_card(sentiment):
    sentiment = sentiment.lower()

    if sentiment == "positive":
        color = "#d4edda"
        border = "#28a745"
    elif sentiment == "negative":
        color  = "#f8d7da"
        border = "#dc3545"
    else:
        color = "#fff3cd"
        border = "#ffc107"

    card_html = f""" 
    <div style="
    background-color:{color}; border-left: 6px solid {border}; padding: 15px; border-radius: 8px; font-size:18px;font-weight:bold;margin-top:15px">
    </div>"""

    st.markdown(card_html, unsafe_allow_html=True)


if st.button("Analyze & Speak"):
    if not user_input.strip():
        st.info("Please enter a review first.")
    else:
        with st.spinner("Analyzing....."):
            result = analyze_sentiment(user_input)
        #st.success(f"Sentiment: **{result}**")
        show_sentiment_card(result)

        tts = gTTS(text = result, lang="en", slow=False)
        mp3_fp = BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0)

        audio_bytes = mp3_fp.read()
        audio_b64 = base64.b64encode(audio_bytes).decode()
        
        audio_html = f""" <audio controls autoplay>
        <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3"></audio>"""
        st.markdown(audio_html, unsafe_allow_html=True)