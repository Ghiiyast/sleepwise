# SleepWise: Klasifikasi Kualitas Tidur dan Rekomendasi Pola Hidup Sehat

Proyek UAS individu. Pembuat: (Ghiyast Afif Ajuang Prakasa) (NIM (253307053)).
Mata kuliah (Sistem Cerdas).

> **Disclaimer:** SleepWise bersifat edukatif dan **bukan alat diagnosis atau saran medis**.

## Masalah yang diselesaikan
Banyak orang tidak tahu apakah kebiasaan hariannya berkaitan dengan kualitas tidur yang baik atau buruk. SleepWise memperkirakan kategori kualitas tidur (Rendah, Sedang, Baik) dari lima data gaya hidup, lalu menampilkan saran pola hidup sederhana.

## Dataset
- Sumber: Kaggle, *Sleep Health and Lifestyle Dataset*: https://www.kaggle.com/datasets/uom190346a/sleep-health-and-lifestyle-dataset
- Lisensi: CC0: Public Domain
- Jumlah data: 374 baris awal. Setelah baris kembar dibuang berdasarkan 5 fitur + target: **106 baris** (Sedang 60, Baik 44, Rendah 2).
- Fitur input (5): `Age`, `Sleep Duration`, `Stress Level`, `Physical Activity Level`, `Daily Steps`.
- Target: `Quality of Sleep` dikelompokkan menjadi kolom `Kategori`: `<= 4` Rendah, `5-7` Sedang, `> 7` Baik.
- Deskripsi dataset tidak menjelaskan rinci cara data dikumpulkan, sehingga hasil model tidak boleh dianggap mewakili populasi nyata.
- Hanya datanya yang diambil dari sumber. Program dibuat untuk proyek ini.

## Metode
Klasifikasi *machine learning* dengan scikit-learn. Tidak ada Sistem Pakar, Fuzzy, Algoritma Genetika, Jaringan Syaraf Tiruan, maupun LLM/RAG.
- Preprocessing: buang baris kembar, buat kolom `Kategori` dari target.
- Pembagian data: 80% latih (84), 20% uji (22), `test_size=0.2`, `random_state=42`.
- Ketidakseimbangan kelas: `class_weight="balanced"`.
- Model: **Decision Tree Classifier** (`max_depth=3`). Pohon dangkal dipakai agar mudah dijelaskan.
- Rekomendasi pola hidup **bukan bagian dari model**. Rekomendasi dibuat dengan aturan `if-else` biasa di `prediksi/rekomendasi.py` dari input pengguna dan hasil prediksi. Ambang batasnya (misalnya tidur < 6 jam, stres >= 7) adalah aturan sederhana buatan pengembang.

## Hasil dan evaluasi (data uji)
Akurasi: **81,82%** (18 dari 22 data uji benar).

| Kelas | Precision | Recall | F1 | Jumlah data uji |
|---|---|---|---|---|
| Rendah | 0,00 | 0,00 | 0,00 | 0 |
| Sedang | 0,91 | 0,77 | 0,83 | 13 |
| Baik | 0,80 | 0,89 | 0,84 | 9 |

Confusion matrix (baris = kelas sebenarnya, kolom = prediksi; urutan Rendah, Sedang, Baik):

```
[[0, 0, 0],
 [1, 10, 2],
 [0, 1, 8]]
```

Pembanding sederhana: jika selalu menebak "Sedang", akurasi di data uji yang sama sekitar 59,1% (13 dari 22).

Feature importance: `Sleep Duration` 0,882, `Stress Level` 0,118, tiga fitur lain 0,000.

Hasil lengkap dari pelatihan ada di `ml/model/hasil_evaluasi.txt`.

## Refleksi singkat
- **Berhasil:** model mengenali kelas Sedang dan Baik dengan cukup baik (F1 0,83 dan 0,84), dan akurasinya lebih tinggi dari tebakan kelas terbanyak.
- **Wawasan:** hampir seluruh keputusan pohon bertumpu pada durasi tidur, lalu tingkat stres. Aktivitas fisik, langkah harian, dan usia tidak dipakai pohon.
- **Kurang berhasil:** kelas Rendah hanya punya 2 contoh dan tidak ada di data uji, jadi kemampuan model mengenalinya tidak dapat dinilai. Prediksi Rendah tidak dapat diandalkan.
- **Keterbatasan:** data hanya 106 baris dan data uji hanya 22, sehingga akurasi mudah berubah jika pembagian data berbeda. Hanya satu pembagian latih/uji yang dievaluasi, tanpa validasi silang dan tanpa perbandingan dengan model lain. Asal data tidak dijelaskan rinci.
- **Rencana perbaikan:** menambah data (terutama kelas Rendah), memakai validasi silang, dan membandingkan dengan model lain.

## Struktur proyek
```
data/                       dataset CSV
ml/latih_model.py           melatih dan mengevaluasi model
ml/model/                   model (.joblib) dan hasil_evaluasi.txt
sleepwise_project/          pengaturan Django
prediksi/ml_service.py      memuat model dan menghitung prediksi
prediksi/rekomendasi.py     aturan if-else rekomendasi
prediksi/forms.py           formulir dan validasi
prediksi/views.py           logika halaman
prediksi/templates/         tampilan HTML (base, dashboard, prediksi, hasil, tentang)
prediksi/static/            CSS
requirements.txt            daftar dependensi
```

## Cara menjalankan aplikasi

Pastikan Python 3 sudah terpasang (dikembangkan dengan Python 3.15, Django 6.1.3, scikit-learn 1.9.1). Dari folder proyek, jalankan di PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py runserver
```

Buka `http://127.0.0.1:8000/` di browser. Halaman **Dashboard** adalah beranda, **Prediksi** untuk mengisi data dan melihat hasil, serta **Tentang** untuk alur sistem, dataset, metrik, keterbatasan, dan disclaimer.

Untuk melatih ulang model (opsional):

```powershell
python ml/latih_model.py
```

Model sebaiknya dimuat dengan versi scikit-learn yang sama dengan saat pelatihan. Jika muncul peringatan versi, latih ulang model dengan perintah di atas.

## Cara membaca demo

1. Dari Dashboard, pilih **Prediksi**.
2. Isi usia, durasi tidur, tingkat stres, aktivitas fisik, dan langkah harian, lalu kirim formulir.
3. Baca kategori sebagai perkiraan model, bukan kepastian atau diagnosis.
4. Baca daftar rekomendasi di bawahnya. Rekomendasi itu aturan `if-else` sederhana, bukan keluaran model.
5. Gunakan halaman Tentang untuk melihat sumber data, metrik, dan keterbatasan.

Contoh isian untuk mencoba cabang aturan yang berbeda:

| Skenario | Usia | Durasi tidur | Stres | Aktivitas | Langkah |
|---|---|---|---|---|---|
| A (tidur kurang, stres tinggi) | 30 | 5,5 | 8 | 20 | 3000 |
| B (kondisi sedang) | 35 | 6,5 | 5 | 45 | 6000 |
| C (kondisi baik) | 28 | 7,5 | 3 | 60 | 8000 |
