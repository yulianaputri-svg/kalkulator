import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Masukkan angka pertama:", value=0.0)
num2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilih operasi
operation = st.selectbox(
    "Pilih operasi:",
    ["Tambah (+)", "Kurang (-)", "Kali (*)", "Bagi (÷)"]
)

# Proses hasil
if operation == "Tambah (+)":
    hasil = num1 + num2
elif operation == "Kurang (-)":
    hasil = num1 - num2
elif operation == "Kali (*)":
    hasil = num1 * num2
elif operation == "Bagi (÷)":
    if num2 != 0:
        hasil = num1 / num2
    else:
        hasil = "Error: Tidak bisa membagi dengan nol!"

# Tombol hitung
if st.button("Hitung"):
    st.write("### Hasil:", hasil)
