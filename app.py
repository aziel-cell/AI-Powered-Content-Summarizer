import streamlit as st
from google import genai # Library baru sesuai saran error
from youtube_transcript_api import YouTubeTranscriptApi
from newspaper import Article

# Konfigurasi AI (Versi Baru)
client = genai.Client(api_key="PASTE_API_KEY_KAMU_DISINI")

st.set_page_config(page_title="AI Summarizer", page_icon="🚀")
st.title("🚀 AI Content Summarizer")
st.caption("Rangkum Video YouTube atau Artikel Blog dalam sekejap")

url = st.text_input("Masukkan URL Artikel atau YouTube:")

if st.button("Rangkum Sekarang"):
    if not url:
        st.warning("Masukkan URL dulu ya!")
    else:
        with st.spinner("Sedang memproses konten..."):
            try:
                text_content = ""

                # Logika jika URL YouTube
                if "youtube.com" in url or "youtu.be" in url:
                    video_id = url.split("v=")[1].split("&")[0] if "v=" in url else url.split("/")[-1]
                    transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['id', 'en'])
                    text_content = " ".join([t['text'] for t in transcript])

                # Logika jika URL Artikel
                else:
                    article = Article(url)
                    article.download()
                    article.parse()
                    text_content = article.text

                # Kirim ke Gemini (Sintaks Library Baru)
                response = client.models.generate_content(
                    model="gemini-2.0-flash", # Pakai model terbaru yang lebih cepat
                    contents=f"Rangkum teks berikut menjadi poin-poin penting dalam bahasa Indonesia: {text_content}"
                )

                st.subheader("✅ Hasil Rangkuman:")
                st.write(response.text)

            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")
