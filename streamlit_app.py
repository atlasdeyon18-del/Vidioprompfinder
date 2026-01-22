import streamlit as st  # Baris ini WAJIB ada agar tidak muncul error 'st is not defined'

st.set_page_config(page_title="Video Prompt Finder", page_icon="📹")
st.title("📹 Video Prompt Finder")
st.subheader("Ubah video menjadi prompt AI dengan mudah")

uploaded_file = st.file_uploader("Upload videomu di sini...", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    st.video(uploaded_file)
    st.success("Video berhasil dimuat!")
    if st.button("Hasilkan Prompt AI"):
        st.info("Fitur AI sedang memproses... Mohon masukkan API Key di Secrets.")
else:
    st.info("Silakan pilih file video untuk memulai.")