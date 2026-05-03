import streamlit as st
import pandas as pd
import plotly.express as px

# Pengaturan halaman
st.set_page_config(page_title="Dashboard Pajak - Latihan", layout="wide")

# Judul Utama
st.title("📊 Dashboard Penerimaan Pajak - Latihan")
st.markdown("---")

# Membaca Data Excel
df = pd.read_excel("data_penerimaan_pajak.xlsx")

# Membuat Filter di Sidebar
st.sidebar.header("Pilihan Data")
pilih_tahun = st.sidebar.selectbox("Pilih Tahun:", df["Tahun"].unique())

# Menyaring data berdasarkan pilihan tahun
df_filtered = df[df["Tahun"] == pilih_tahun]

# Menampilkan Ringkasan (KPI)
total_realisasi = df_filtered["Realisasi"].sum()
total_target = df_filtered["Target"].sum()
persentase = (total_realisasi / total_target) * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total Realisasi", f"Rp {total_realisasi:,.0f} jt")
col2.metric("Total Target", f"Rp {total_target:,.0f} jt")
col3.metric("Capaian", f"{persentase:.2f}%")

st.markdown("---")

# Membuat Grafik
fig = px.bar(
    df_filtered, 
    x="Bulan", 
    y="Realisasi", 
    color="Jenis_Pajak",
    title=f"Realisasi Pajak Tahun {pilih_tahun}",
    barmode="group"
)

st.plotly_chart(fig, use_container_width=True)
