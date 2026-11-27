def buat_rekomendasi(kategori, usia, durasi_tidur, stres, aktivitas, langkah):
    """Mengembalikan daftar (list) saran berupa teks."""
    saran = []

    # --- Aturan berdasarkan durasi tidur ---
    if durasi_tidur < 6:
        saran.append(
            "Durasi tidurmu masih kurang dari 6 jam. Usahakan tidur 7-8 jam "
            "per malam dengan jam tidur dan bangun yang teratur."
        )
    elif durasi_tidur < 7:
        saran.append(
            "Durasi tidurmu hampir cukup. Coba tambah 30-60 menit "
            "agar mendekati 7-8 jam per malam."
        )
    elif durasi_tidur > 9:
        saran.append(
            "Durasi tidurmu cukup panjang (lebih dari 9 jam). Perhatikan "
            "apakah kamu tetap merasa segar saat bangun."
        )
    else:
        saran.append(
            "Durasi tidurmu sudah baik. Pertahankan jadwal tidur yang konsisten."
        )

    # --- Aturan berdasarkan tingkat stres ---
    if stres >= 7:
        saran.append(
            "Tingkat stresmu tinggi. Coba latihan pernapasan, meditasi singkat, "
            "atau kurangi layar gawai 1 jam sebelum tidur."
        )
    elif stres >= 4:
        saran.append(
            "Tingkat stresmu sedang. Sisihkan waktu untuk hobi atau "
            "istirahat sejenak di sela aktivitas harian."
        )
    else:
        saran.append("Tingkat stresmu rendah. Bagus, pertahankan ya.")

    # --- Aturan berdasarkan aktivitas fisik (menit per hari) ---
    if aktivitas < 30:
        saran.append(
            "Aktivitas fisikmu masih rendah. Coba olahraga ringan "
            "(jalan cepat, bersepeda) minimal 30 menit per hari."
        )
    elif aktivitas >= 90:
        saran.append(
            "Aktivitas fisikmu sangat tinggi. Pastikan tubuh juga "
            "mendapat waktu pemulihan yang cukup."
        )
    else:
        saran.append("Aktivitas fisikmu sudah cukup baik. Pertahankan.")

    # --- Aturan berdasarkan langkah harian ---
    if langkah < 5000:
        saran.append(
            "Langkah hariannya masih sedikit. Coba tambah jalan kaki "
            "secara bertahap menuju sekitar 7.000-8.000 langkah per hari."
        )

    # --- Aturan tambahan berdasarkan hasil prediksi ---
    if kategori == "Rendah":
        saran.append(
            "Prediksi kualitas tidurmu Rendah. Jika keluhan tidur berlangsung "
            "lama, sebaiknya konsultasikan ke tenaga kesehatan."
        )
    elif kategori == "Sedang":
        saran.append(
            "Prediksi kualitas tidurmu Sedang. Masih ada ruang untuk "
            "perbaikan lewat saran di atas."
        )
    else:
        saran.append(
            "Prediksi kualitas tidurmu Baik. Teruskan kebiasaan sehatmu."
        )

    return saran