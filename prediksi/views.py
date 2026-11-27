import pandas as pd

from django.conf import settings
from django.http import FileResponse
from django.shortcuts import render

from .forms import FilterDatasetForm, FormPrediksi
from .ml_service import prediksi_kualitas
from .rekomendasi import buat_rekomendasi

DATASET_PATH = settings.BASE_DIR / "data" / "Sleep_health_and_lifestyle_dataset.csv"
DATASET_FEATURES = [
    "Age",
    "Sleep Duration",
    "Stress Level",
    "Physical Activity Level",
    "Daily Steps",
]
DATASET_TARGET = "Quality of Sleep"


def dashboard(request):
    return render(request, "prediksi/dashboard.html")


def prediksi(request):
    if request.method == "POST":
        form = FormPrediksi(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            kategori = prediksi_kualitas(
                d["usia"],
                d["durasi_tidur"],
                d["stres"],
                d["aktivitas"],
                d["langkah"],
            )
            saran = buat_rekomendasi(
                kategori,
                d["usia"],
                d["durasi_tidur"],
                d["stres"],
                d["aktivitas"],
                d["langkah"],
            )
            return render(
                request,
                "prediksi/hasil.html",
                {
                    "kategori": kategori,
                    "data": d,
                    "saran": saran,
                },
            )
    else:
        form = FormPrediksi()
    return render(request, "prediksi/prediksi.html", {"form": form})


def tentang(request):
    return render(request, "prediksi/tentang.html")


def dataset(request):
    original = pd.read_csv(DATASET_PATH)
    clean = original.drop_duplicates(
        subset=DATASET_FEATURES + [DATASET_TARGET]
    ).copy()
    clean["Kategori"] = clean[DATASET_TARGET].apply(kategori_tidur)
    jumlah_bersih = len(clean)

    form = FilterDatasetForm(request.GET)
    if form.is_valid():
        kategori = form.cleaned_data["kategori"]
        durasi_min = form.cleaned_data["durasi_min"]
        stres_max = form.cleaned_data["stres_max"]

        if kategori:
            clean = clean[clean["Kategori"] == kategori]
        if durasi_min is not None:
            clean = clean[clean["Sleep Duration"] >= float(durasi_min)]
        if stres_max is not None:
            clean = clean[clean["Stress Level"] <= stres_max]

    kolom_tabel = {
        "Age": "usia",
        "Sleep Duration": "durasi_tidur",
        "Stress Level": "stres",
        "Physical Activity Level": "aktivitas",
        "Daily Steps": "langkah",
        DATASET_TARGET: "skor_tidur",
        "Kategori": "kategori",
    }
    rows = (
        clean.rename(columns=kolom_tabel)[list(kolom_tabel.values())]
        .to_dict("records")
    )

    return render(
        request,
        "prediksi/dataset.html",
        {
            "form": form,
            "nama_file": DATASET_PATH.name,
            "jumlah_asli": len(original),
            "jumlah_bersih": jumlah_bersih,
            "jumlah_fitur": len(DATASET_FEATURES),
            "jumlah_tampil": len(rows),
            "rows": rows,
        },
    )


def unduh_dataset(request):
    return FileResponse(
        open(DATASET_PATH, "rb"),
        as_attachment=True,
        filename=DATASET_PATH.name,
    )


def kategori_tidur(skor):
    if skor <= 4:
        return "Rendah"
    if skor <= 7:
        return "Sedang"
    return "Baik"