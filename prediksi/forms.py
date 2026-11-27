from django import forms


class FormPrediksi(forms.Form):
    usia = forms.IntegerField(
        label="Usia (tahun)",
        min_value=10,
        max_value=100,
    )
    durasi_tidur = forms.FloatField(
        label="Durasi tidur (jam per hari)",
        min_value=2,
        max_value=14,
        widget=forms.NumberInput(attrs={"step": "0.1"}),
    )
    stres = forms.IntegerField(
        label="Tingkat stres (1 = rendah, 10 = tinggi)",
        min_value=1,
        max_value=10,
    )
    aktivitas = forms.IntegerField(
        label="Aktivitas fisik (menit per hari)",
        min_value=0,
        max_value=300,
    )
    langkah = forms.IntegerField(
        label="Jumlah langkah harian",
        min_value=0,
        max_value=40000,
    )


class FilterDatasetForm(forms.Form):
    kategori = forms.ChoiceField(
        label="Kategori kualitas tidur",
        required=False,
        choices=(
            ("", "Semua"),
            ("Rendah", "Rendah"),
            ("Sedang", "Sedang"),
            ("Baik", "Baik"),
        ),
    )
    durasi_min = forms.DecimalField(
        label="Durasi tidur minimum (jam)",
        required=False,
        min_value=0,
        max_value=24,
        decimal_places=2,
        widget=forms.NumberInput(attrs={"step": "0.1"}),
    )
    stres_max = forms.IntegerField(
        label="Tingkat stres maksimum",
        required=False,
        min_value=1,
        max_value=10,
    )