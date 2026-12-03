
import streamlit as st
import pandas as pd

st.title("Dashboard Penjualan Kantin Per Hari")

file = st.sidebar.file_uploader(
    "Unggah CSV Penjualan Kantin",
    type="csv"
)
if file is not None:
    df = pd.read_csv(file)
    # Menghapus kolom index tambahan jika ada
    if "index" in df.columns:
        df = df.drop(columns=["index"])

    # Mengubah tanggal menjadi format tanggal
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    # Filter berdasarkan tanggal
    tanggal = st.sidebar.selectbox(
        "Pilih Tanggal",
        df["tanggal"].dt.strftime("%Y-%m-%d").unique()
    )
    data = df[
        df["tanggal"].dt.strftime("%Y-%m-%d") == tanggal
    ]
    # Menghitung total penjualan
    total_penjualan = df["total_penjualan_rp"].sum()
    total_transaksi = df["jumlah_transaksi"].sum()
    rata_penjualan = df["total_penjualan_rp"].mean()
    # Menampilkan informasi penjualan
    kol1, kol2, kol3 = st.columns(3)
    kol1.metric(
        "Total Penjualan",
        f"Rp{total_penjualan:,.0f}"
    )
    kol2.metric(
        "Total Transaksi",
        f"{total_transaksi:,}"
    )
    kol3.metric(
        "Rata-rata Penjualan per Hari",
        f"Rp{rata_penjualan:,.0f}"
    )
    # Menampilkan data
    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    with tab1:
        st.subheader("Data Penjualan")
        st.dataframe(data, use_container_width=True)
    with tab2:
        st.subheader("Grafik Penjualan Kantin")
        st.bar_chart(
            df,
            x="tanggal",
            y="total_penjualan_rp"
        )
else:
    st.info("Silakan unggah file CSV penjualan kantin.")
