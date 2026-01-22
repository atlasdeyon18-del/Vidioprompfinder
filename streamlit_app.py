import streamlit as st
import google.generativeai as genai
import time

# Konfigurasi Halaman
st.set_page_config(page_title="Video Prompt Finder AI", page_icon="📹")
st.title("📹 Video Prompt Finder AI")

# Ambil API Key dari Secrets Streamlit
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

st.subheader("Upload video untuk dianalisis oleh AI")
uploaded_file = st.file_uploader("Pilih file video...", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    # Simpan file sementara
    with open("temp_video.mp4", "wb") as f:
        f.write(uploaded_file.read())
    
    st.video("temp_video.mp4")
    
    if st.button("🪄 Hasilkan Prompt AI Sekarang"):
        try:
            with st.spinner("Sedang mengupload ke server AI..."):
                video_file = genai.upload_file(path="temp_video.mp4")
                
                # Tunggu proses pemrosesan video di sisi Google
                while video_file.state.name == "PROCESSING":
                    time.sleep(2)
                    video_file = genai.get_file(video_file.name)

            with st.spinner("AI sedang menonton dan menulis prompt..."):
                model = genai.GenerativeModel(model_name="gemini-1.5-flash")
                response = model.generate_content([
                    "Tuliskan deskripsi prompt yang sangat detail untuk video ini agar bisa dibuat ulang menggunakan AI video generator seperti Runway atau Sora. Sertakan detail pencahayaan, gerakan kamera, dan gaya visual.",
                    video_file
                ])
                
                st.success("Berhasil! Berikut Prompt AI kamu:")
                st.text_area("Copy Prompt ini:", value=response.text, height=250)
                
        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")