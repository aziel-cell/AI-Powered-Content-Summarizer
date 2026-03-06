import streamlit as st
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
from newspaper import Article

# Konfigrasi AI
genai.configure(api_key="AIzaSyBxio-hcbE-MaZ-X2AUL5KBnb0ts99Yu74")
model = genai.GenerativeModel('gemini-1.5-flash')

st.title(" 🚀 AI Content Summarizer")
url = st.text_input("https://youtu.be/YKYc059wYfc?si=SGtToR9iEAJtA3_U:")

if st.button("Rangkum Sekarang"):
    with st.spinner("Sedang membaca konten"):
      try:
        text_content = ""

        # Logika Jika URL Youtube
        if "youtube.com" in url or "youtu.be" in url:
            video_id = url.split("v=")[-1].split("&")[0] if "v=" in url else url.split("/")[-1]
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            text_content = " ".join([entry['text'] for entry in transcript])

            # Logika Jika URL Artikel
        else:
            article = Article(url)
            article.download()
            article.parse()
            text_content = article.text

        # Kirim ke Gemini
        prompt = f"Rangkum konten berikut menjadi poin-poin penting yang mudah dipahami dalam bahasa Indonesia :\n\n{text_content}"
        response = model.generate_content(prompt)

        st.subheader("Hasil Ringkasan:")
        st.write(response.text)

      except Exception as e:
        st.error(f"Waduh ada masalahh: {str(e)}")
