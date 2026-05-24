# =========================
# GRAVITITRI WEB APP
# Streamlit Project
# =========================

import streamlit as st

# -------------------------
# KONFIGURASI HALAMAN
# -------------------------
st.set_page_config(
    page_title="GraviTitri",
    page_icon="🧪",
    layout="wide"
)

# -------------------------
# CSS CUSTOM
# -------------------------
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

h1, h2, h3 {
    color: #1b2a4e;
}

.stButton>button {
    border-radius: 10px;
    background-color: #3b82f6;
    color: white;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton>button:hover {
    background-color: #2563eb;
}

.block-container {
    padding-top: 2rem;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title("🧪 GraviTitri")
st.sidebar.caption("Kalkulator Kimia")

menu = st.sidebar.radio(
    "Pilih Menu",
    [
        "Beranda",
        "Pengenceran Larutan",
        "Molaritas",
        "Normalitas",
        "ppm",
        "% b/b",
        "% b/v",
        "% v/v",
        "BE",
        "Kadar Air",
        "Kadar Abu",
        "Tentang"
    ]
)

# =========================
# BERANDA
# =========================
if menu == "Beranda":

    st.title("🧪 Perhitungan Rumus Gravimetri & Titrimetri")

    st.markdown("""
    ### Selamat Datang di GraviTitri
    Aplikasi ini membantu mahasiswa Analisis Kimia dalam:
    - Menghitung pengenceran larutan
    - Menghitung molaritas & normalitas
    - Menghitung ppm
    - Menghitung persen kadar
    - Menghitung gravimetri
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("⚡ Cepat")
    with col2:
        st.success("🎯 Akurat")
    with col3:
        st.warning("🧪 Mudah Digunakan")

# =========================
# PENGENCERAN
# =========================
elif menu == "Pengenceran Larutan":

    st.header("Pengenceran Larutan")

    st.latex(r"M_1V_1 = M_2V_2")

    M1 = st.number_input("M1 (Konsentrasi awal)", min_value=0.0)
    V1 = st.number_input("V1 (Volume awal mL)", min_value=0.0)
    M2 = st.number_input("M2 (Konsentrasi akhir)", min_value=0.0)

    if st.button("Hitung Pengenceran"):

        if M2 != 0:
            V2 = (M1 * V1) / M2
            st.success(f"Volume akhir (V2) = {V2:.2f} mL")
        else:
            st.error("M2 tidak boleh 0")

# =========================
# MOLARITAS
# =========================
elif menu == "Molaritas":

    st.header("Molaritas")

    st.latex(r"M = \frac{massa}{Mr \times V}")

    massa = st.number_input("Massa zat (g)", min_value=0.0)
    mr = st.number_input("Mr (g/mol)", min_value=0.0)
    volume = st.number_input("Volume larutan (L)", min_value=0.0)

    if st.button("Hitung Molaritas"):

        if mr != 0 and volume != 0:
            M = massa / (mr * volume)
            st.success(f"Molaritas = {M:.4f} M")
        else:
            st.error("Mr dan Volume tidak boleh 0")

# =========================
# NORMALITAS
# =========================
elif menu == "Normalitas":

    st.header("Normalitas")

    st.latex(r"N = \frac{massa}{BE \times V}")

    massa = st.number_input("Massa zat (g)", min_value=0.0)
    BE = st.number_input("Bobot Ekivalen", min_value=0.0)
    volume = st.number_input("Volume larutan (L)", min_value=0.0)

    if st.button("Hitung Normalitas"):

        if BE != 0 and volume != 0:
            N = massa / (BE * volume)
            st.success(f"Normalitas = {N:.4f} N")
        else:
            st.error("BE dan Volume tidak boleh 0")

# =========================
# PPM
# =========================
elif menu == "ppm":

    st.header("ppm (mg/L)")

    st.latex(r"ppm = \frac{massa\ (mg)}{volume\ (L)}")

    massa = st.number_input("Massa zat (mg)", min_value=0.0)
    volume = st.number_input("Volume larutan (L)", min_value=0.0)

    if st.button("Hitung ppm"):

        if volume != 0:
            ppm = massa / volume
            st.success(f"ppm = {ppm:.2f} mg/L")
        else:
            st.error("Volume tidak boleh 0")

# =========================
# % b/b
# =========================
elif menu == "% b/b":

    st.header("% b/b")

    st.latex(r"\%\ b/b = \frac{massa\ zat}{massa\ larutan} \times 100")

    zat = st.number_input("Massa zat terlarut (g)", min_value=0.0)
    larutan = st.number_input("Massa larutan (g)", min_value=0.0)

    if st.button("Hitung % b/b"):

        if larutan != 0:
            hasil = (zat / larutan) * 100
            st.success(f"% b/b = {hasil:.2f}%")
        else:
            st.error("Massa larutan tidak boleh 0")

# =========================
# % b/v
# =========================
elif menu == "% b/v":

    st.header("% b/v")

    st.latex(r"\%\ b/v = \frac{massa\ zat}{volume\ larutan} \times 100")

    zat = st.number_input("Massa zat (g)", min_value=0.0)
    volume = st.number_input("Volume larutan (mL)", min_value=0.0)

    if st.button("Hitung % b/v"):

        if volume != 0:
            hasil = (zat / volume) * 100
            st.success(f"% b/v = {hasil:.2f}%")
        else:
            st.error("Volume tidak boleh 0")

# =========================
# % v/v
# =========================
elif menu == "% v/v":

    st.header("% v/v")

    st.latex(r"\%\ v/v = \frac{volume\ zat}{volume\ larutan} \times 100")

    zat = st.number_input("Volume zat (mL)", min_value=0.0)
    volume = st.number_input("Volume larutan (mL)", min_value=0.0)

    if st.button("Hitung % v/v"):

        if volume != 0:
            hasil = (zat / volume) * 100
            st.success(f"% v/v = {hasil:.2f}%")
        else:
            st.error("Volume larutan tidak boleh 0")

# =========================
# BE
# =========================
elif menu == "BE":

    st.header("Bobot Ekivalen")

    st.latex(r"BE = \frac{Mr}{n}")

    mr = st.number_input("Mr", min_value=0.0)
    n = st.number_input("Valensi (n)", min_value=1.0)

    if st.button("Hitung BE"):

        hasil = mr / n
        st.success(f"BE = {hasil:.2f} g/ekivalen")

# =========================
# KADAR AIR
# =========================
elif menu == "Kadar Air":

    st.header("Kadar Air")

    st.latex(r"\%\ Kadar\ Air = \frac{massa\ awal - massa\ akhir}{massa\ awal} \times 100")

    awal = st.number_input("Massa awal (g)", min_value=0.0)
    akhir = st.number_input("Massa akhir (g)", min_value=0.0)

    if st.button("Hitung Kadar Air"):

        if awal != 0:
            hasil = ((awal - akhir) / awal) * 100
            st.success(f"Kadar Air = {hasil:.2f}%")
        else:
            st.error("Massa awal tidak boleh 0")

# =========================
# KADAR ABU
# =========================
elif menu == "Kadar Abu":

    st.header("Kadar Abu")

    st.latex(r"\%\ Kadar\ Abu = \frac{massa\ abu}{massa\ sampel} \times 100")

    abu = st.number_input("Massa abu (g)", min_value=0.0)
    sampel = st.number_input("Massa sampel (g)", min_value=0.0)

    if st.button("Hitung Kadar Abu"):

        if sampel != 0:
            hasil = (abu / sampel) * 100
            st.success(f"Kadar Abu = {hasil:.2f}%")
        else:
            st.error("Massa sampel tidak boleh 0")

# =========================
# TENTANG
# =========================
elif menu == "Tentang":

    st.header("Tentang Aplikasi")

    st.write("""
    Aplikasi GraviTitri dibuat untuk membantu mahasiswa
    Analisis Kimia dalam melakukan perhitungan praktikum
    gravimetri dan titrimetri secara cepat dan akurat.
    """)

    st.info("👨‍💻 Dibuat menggunakan Streamlit & Python")
