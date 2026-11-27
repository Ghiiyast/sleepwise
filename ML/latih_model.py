from pathlib import Path
import pandas as pd

# --- Lokasi file dataset ---
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "Sleep_health_and_lifestyle_dataset.csv"

# --- Fitur input dan target ---
FITUR = [
    "Age",
    "Sleep Duration",
    "Stress Level",
    "Physical Activity Level",
    "Daily Steps",
]
TARGET = "Quality of Sleep"

# --- Tahap 1: baca dan periksa dataset ---
df = pd.read_csv(DATA_PATH)
print("Jumlah baris dan kolom:", df.shape)
print("\nData kosong per kolom:")
print(df.isnull().sum())

# --- Tahap 2: buang data kembar ---
jumlah_awal = len(df)
df = df.drop_duplicates(subset=FITUR + [TARGET])
print(f"\nBaris sebelum buang duplikat: {jumlah_awal}")
print(f"Baris setelah buang duplikat: {len(df)}")


# --- Tahap 3: buat kategori kualitas tidur ---
def buat_kategori(nilai):
    if nilai <= 4:
        return "Rendah"
    elif nilai <= 7:
        return "Sedang"
    else:
        return "Baik"


df["Kategori"] = df[TARGET].apply(buat_kategori)
print("\nJumlah data per kategori:")
print(df["Kategori"].value_counts())

# ===== Tahap 4 sampai 6 =====
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# --- Tahap 4: pisahkan input (X) dan target (y), lalu bagi data ---
X = df[FITUR]
y = df["Kategori"]

X_latih, X_uji, y_latih, y_uji = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"\nData latih: {len(X_latih)} baris, data uji: {len(X_uji)} baris")

# --- Tahap 5: latih model Decision Tree ---
model = DecisionTreeClassifier(
    max_depth=3,
    class_weight="balanced",
    random_state=42,
)
model.fit(X_latih, y_latih)

# --- Evaluasi memakai data uji ---
URUTAN_KELAS = ["Rendah", "Sedang", "Baik"]
y_prediksi = model.predict(X_uji)

akurasi = accuracy_score(y_uji, y_prediksi)
laporan = classification_report(
    y_uji, y_prediksi, labels=URUTAN_KELAS, zero_division=0
)
matriks = confusion_matrix(y_uji, y_prediksi, labels=URUTAN_KELAS)

print(f"\nAkurasi pada data uji: {akurasi:.2%}")
print("\nLaporan klasifikasi:")
print(laporan)
print("Confusion matrix (baris = sebenarnya, kolom = prediksi)")
print("Urutan: Rendah, Sedang, Baik")
print(matriks)

print("\nPentingnya tiap fitur:")
for nama, nilai in zip(FITUR, model.feature_importances_):
    print(f"  {nama}: {nilai:.3f}")

# --- Tahap 6: simpan model dan hasil evaluasi ---
FOLDER_MODEL = BASE_DIR / "ml" / "model"
FOLDER_MODEL.mkdir(parents=True, exist_ok=True)

joblib.dump(
    {"model": model, "fitur": FITUR, "urutan_kelas": URUTAN_KELAS},
    FOLDER_MODEL / "sleepwise_model.joblib",
)

with open(FOLDER_MODEL / "hasil_evaluasi.txt", "w", encoding="utf-8") as f:
    f.write(f"Data latih: {len(X_latih)}, data uji: {len(X_uji)}\n")
    f.write(f"Akurasi: {akurasi:.2%}\n\n")
    f.write(laporan)
    f.write(f"\nConfusion matrix (Rendah, Sedang, Baik):\n{matriks}\n")

print("\nModel dan hasil evaluasi tersimpan di ml/model/")