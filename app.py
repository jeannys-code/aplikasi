import streamlit as st

st.set_page_config(
    page_title="Matrix Image App",
    page_icon="🖼️",
    layout="wide"
)

# ===================
# GLOBAL CSS (Aesthetic Green Theme)
# ===================
st.markdown("""
<style>
body {
    background-color: #f5f8f4;
}
.main-title {
    font-size: 42px;
    text-align: center;
    color: #2c5e43;
    font-weight: 700;
}
.sub-text {
    text-align: center;
    font-size: 18px;
    color: #6c7c70;
}
.card {
    background: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

# ===================
# HOME PAGE INSIDE MAIN
# ===================

st.markdown("<h1 class='main-title'>Matrix Transformations App</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-text'>Image Processing using Matrix Operations</p>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)

st.write("""
Selamat datang di aplikasi transformasi citra berbasis matriks.

Gunakan menu di sebelah kiri:
- **Home** → Halaman utama  
- **Tools** → Melakukan transformasi gambar  
- **Team** → Profil anggota kelompok  
- **Language** → Mengubah bahasa aplikasi  
""")

st.image("assets/banner.png", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)
