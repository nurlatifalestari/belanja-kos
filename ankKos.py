import streamlit as st

st.set_page_config(page_title="Belanja Anak Kos", page_icon="🛒")
st.title("🛒 Aplikasi Daftar Belanja Anak Kos")
st.write("Catat kebutuhan kos supaya tidak lupa saat di warung!")

# Menyimpan data di memori sesi browser (List of Dictionary)
if "belanjaan" not in st.session_state:
    st.session_state.belanjaan = [
        {"barang": "Beras", "jumlah": "5 kg", "status": "Belum dibeli"},
        {"barang": "Sabun mandi", "jumlah": "1", "status": "Belum dibeli"},
        {"barang": "Telur", "jumlah": "10 butir", "status": "Sudah dibeli"}
    ]

# --- FITUR 1: TAMBAH BARANG (CREATE) ---
st.subheader("➕ Tambah Barang Belanjaan")
with st.form("form_tambah", clear_on_submit=True):
    col1, col2 = st.columns([2, 1])
    nama = col1.text_input("Nama Barang", placeholder="Contoh: Gas LPG, Kopi")
    jumlah = col2.text_input("Jumlah", placeholder="Contoh: 1 tabung, 1 renteng")
    tombol_tambah = st.form_submit_button("Tambah ke Daftar")

    if tombol_tambah:
        if nama.strip() != "":
            st.session_state.belanjaan.append({
                "barang": nama,
                "jumlah": jumlah if jumlah.strip() != "" else "1",
                "status": "Belum dibeli"
            })
            st.success(f"'{nama}' berhasil ditambahkan!")
        else:
            st.warning("Nama barang tidak boleh kosong!")

st.divider()

# --- FITUR 2, 3, & 4: LIHAT, TANDAI SELESAI, & HAPUS (READ, UPDATE, DELETE) ---
st.subheader("📋 Daftar Belanja Saat Ini")

if len(st.session_state.belanjaan) == 0:
    st.info("Daftar belanja masih kosong. Yuk tambah barang di atas!")
else:
    for i, item in enumerate(st.session_state.belanjaan):
        col_teks, col_beli, col_hapus = st.columns([3, 1.5, 1])
        
        # Tampilkan teks barang (dicoret jika sudah dibeli)
        if item["status"] == "Sudah dibeli":
            col_teks.markdown(f"✅ ~~**{item['barang']}** ({item['jumlah']})~~")
        else:
            col_teks.markdown(f"⏳ **{item['barang']}** ({item['jumlah']})")

        # Tombol Ubah Status (Update)
        if item["status"] == "Belum dibeli":
            if col_beli.button("Sudah Beli", key=f"beli_{i}"):
                st.session_state.belanjaan[i]["status"] = "Sudah dibeli"
                st.rerun()
        else:
            if col_beli.button("Batal", key=f"batal_{i}"):
                st.session_state.belanjaan[i]["status"] = "Belum dibeli"
                st.rerun()

        # Tombol Hapus (Delete)
        if col_hapus.button("Hapus", key=f"hapus_{i}"):
            st.session_state.belanjaan.pop(i)
            st.rerun()
