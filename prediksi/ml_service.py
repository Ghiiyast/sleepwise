from pathlib import Path

import joblib
import pandas as pd

# --- Lokasi file model yang sudah disimpan di Tahap 6 ---
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml" / "model" / "sleepwise_model.joblib"

# --- Muat model satu kali saja, saat file ini pertama dipakai ---
_paket = joblib.load(MODEL_PATH)
_model = _paket["model"]
_fitur = _paket["fitur"]


def prediksi_kualitas(usia, durasi_tidur, stres, aktivitas, langkah):
    """Menerima 5 input, mengembalikan kategori: Rendah, Sedang, atau Baik."""
    data = pd.DataFrame(
        [[usia, durasi_tidur, stres, aktivitas, langkah]],
        columns=_fitur,
    )
    hasil = _model.predict(data)[0]
    return str(hasil)