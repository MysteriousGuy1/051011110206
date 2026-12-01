import streamlit as st

with st.sidebar:
    st.header("Input Data")

    nama = st.text_input("Nama")
    nim = st.text_input("NIM")

    k1, k2 = st.columns(2)
    harga = k1.number_input("Harga rumah (Rp)", value=500000000, step=10000000)
    dp2 = k2.number_input("Uang muka / DP (%)", value=20.0, step=1.0)

    k1, k2 = st.columns(2)
    tn = k1.number_input("Tenor (tahun)", value=15, step=1)
    bg_thn = k2.number_input("Bunga per tahun (%)", value=8.5, step=0.1)

    k1, k2 = st.columns(2)
    prov2 = k1.number_input("Provisi (%)", value=1.0, step=0.1)
    adm = k2.number_input("Biaya administrasi (Rp)", value=1000000, step=100000)

    k1, k2 = st.columns(2)
    appraisal = k1.number_input("Biaya appraisal (Rp)", value=1000000, step=100000)
    notaris = k2.number_input("Biaya notaris (Rp)", value=5000000, step=100000)

    k1, k2 = st.columns(2)
    asuransi = k1.number_input("Asuransi jiwa dan kebakaran (Rp)", value=6000000, step=100000)
    npoptkp = k2.number_input("NPOPTKP (Rp)", value=80000000, step=5000000)

    tarif = st.number_input("Tarif BPHTB (%)", value=5.0, step=0.5)

    hitung = st.button("Hitung")

st.title("Simulasi KPR")

if(hitung):
    dp = harga * (dp2 / 100)
    sa = harga - dp
    jml_bln = tn * 12
    r = bg_thn / 100 / 12

    ang = sa * r / (1 - (1 + r) ** (-jml_bln))

    list_no = []
    list_ang = []
    list_pokok = []
    list_bunga = []
    list_sisa = []

    sisa_pinjaman = sa
    total_bunga = 0

    for i in range(1, jml_bln + 1):
        bg = sisa_pinjaman * r
        ang_pok = ang - bg
        sisa_pinjaman = sisa_pinjaman - ang_pok
        if(sisa_pinjaman < 1):
            sisa_pinjaman = 0
        total_bunga = total_bunga + bg

        list_no.append(i)
        list_ang.append(f"Rp. {int(ang)}")
        list_pokok.append(f"Rp. {int(ang_pok)}")
        list_bunga.append(f"Rp. {int(bg)}")
        list_sisa.append(f"Rp. {int(sisa_pinjaman)}")

    total_bayar = sa + total_bunga

    provisi = sa * (prov2 / 100)
    bphtb = (harga - npoptkp) * (tarif / 100)
    total_awal = dp + provisi + appraisal + adm + notaris + asuransi + bphtb

    kolom1, kolom2 = st.columns(2)
    with kolom1:
        st.write(f"Nama : {nama}")
    with kolom2:
        st.write(f"NIM : {nim}")

    tab1, tab2, tab3, tab4 = st.tabs(["Hasil Perhitungan", "Dana Saat Akad", "Jadwal Angsuran", "Src Code"])

    with tab1:
        st.subheader("Hasil Perhitungan")
        st.metric("Angsuran per Bulan", f"Rp. {int(ang)}")
        st.write(f"Tetap setiap bulan selama {tn} tahun")

        st.subheader("Ringkasan")
        st.write(f"Harga Rumah = Rp. {int(harga)}")
        st.write(f"Uang Muka {dp2}% = Rp. {int(dp)}")
        st.write(f"Jumlah Pinjaman = Rp. {int(sa)}")
        st.write(f"Tenor = {jml_bln} bulan ({tn} tahun)")
        st.write(f"Bunga = {bg_thn}% per tahun, Anuitas")
        st.write(f"Total Bunga = Rp. {int(total_bunga)}")
        st.write(f"Total Pembayaran = Rp. {int(total_bayar)}")

    with tab2:
        st.subheader("Dana yang disiapkan saat akad")
        st.write(f"Uang Muka = Rp. {int(dp)}")
        st.write(f"Provisi = Rp. {int(provisi)}")
        st.write(f"Appraisal = Rp. {int(appraisal)}")
        st.write(f"Administrasi = Rp. {int(adm)}")
        st.write(f"Notaris = Rp. {int(notaris)}")
        st.write(f"Asuransi = Rp. {int(asuransi)}")
        st.write(f"BPHTB = Rp. {int(bphtb)}")
        st.subheader(f"Total Dana Awal = Rp. {int(total_awal)}")

    with tab3:
        st.subheader("Jadwal Angsuran")
        st.dataframe({
            "No": list_no,
            "Angsuran": list_ang,
            "Pokok": list_pokok,
            "Bunga": list_bunga,
            "Sisa Pinjaman": list_sisa
        })

    with tab4:
        st.subheader("Source Code")
        with open(__file__, "r") as f:
            code = f.read()
            st.code(code, language="python")
else:
    st.write("Isi data di sidebar, lalu klik tombol Hitung.")