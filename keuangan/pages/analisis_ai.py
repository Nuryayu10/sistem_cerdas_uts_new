import streamlit as st
import pandas as pd
from database import engine

if 'login' not in st.session_state or not st.session_state.login:
    st.error("Silakan login terlebih dahulu!")
    st.stop()

# DIUBAH: Judul utama kini menjadi Analisis Keuangan Cerdas
st.title("🧠 Analisis Keuangan Cerdas")
st.markdown("Sistem mendeteksi pola transaksi Anda untuk memberikan arahan pengelolaan kas otomatis.")
st.markdown("---")

df = pd.read_sql("SELECT * FROM keuangan", engine)

if df.empty:
    st.info("Sistem kecerdasan membutuhkan riwayat transaksi untuk memulai kalkulasi analisis.")
else:
    df['pemasukan'] = pd.to_numeric(df['pemasukan'], errors='coerce').fillna(0)
    df['pengeluaran'] = pd.to_numeric(df['pengeluaran'], errors='coerce').fillna(0)

    total_masuk = df['pemasukan'].sum()
    total_keluar = df['pengeluaran'].sum()
    rasio = (total_keluar / total_masuk * 100) if total_masuk > 0 else 0

    st.subheader("📊 Hasil Evaluasi Kesehatan Finansial")
    if rasio > 70:
        st.error(f"🔴 **STATUS: KRITIS / BOROS ({rasio:.1f}%)**")
        st.markdown("> **Rekomendasi:** Pengeluaran Anda berada di zona merah bahaya finansial. Segera potong anggaran hobi/gaya hidup.")
    elif 50 <= rasio <= 70:
        st.warning(f"🟡 **STATUS: WASPADA KONSUMSI ({rasio:.1f}%)**")
        st.markdown("> **Rekomendasi:** Alur pengeluaran cukup stabil, namun upayakan menekan pengeluaran kecil agar target tabungan tetap aman.")
    else:
        st.success(f"🟢 **STATUS: SANGAT SEHAT & IDEAL ({rasio:.1f}%)**")
        st.markdown("> **Rekomendasi:** Manajemen keuangan Anda luar biasa bagus! Anda bisa mulai mengalihkan sisa saldo ke instrumen investasi.")

    df_kat = df.groupby('kategori')['pengeluaran'].sum().reset_index()
    if not df_kat.empty and df_kat['pengeluaran'].sum() > 0:
        bocor_terbesar = df_kat.loc[df_kat['pengeluaran'].idxmax()]
        st.markdown("---")
        st.subheader("🔍 Deteksi Sektor Pengeluaran Terbesar")
        st.info(f"Alokasi dana keluar terbesar Anda berada pada kategori **{bocor_terbesar['kategori']}** dengan total **Rp {bocor_terbesar['pengeluaran']:,.0f}**. Fokuskan penghematan pada sektor ini bulan depan.")