from django.test import TestCase
from django.urls import reverse


class DatasetPageTests(TestCase):
    def test_dataset_page_shows_metadata_and_all_clean_rows(self):
        response = self.client.get(reverse("dataset"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sleep_health_and_lifestyle_dataset.csv")
        self.assertContains(response, "374 data")
        self.assertContains(response, "106 data")
        self.assertEqual(response.context["jumlah_tampil"], 106)

    def test_dataset_filter_limits_rows_to_selected_category(self):
        response = self.client.get(
            reverse("dataset"),
            {"kategori": "Rendah"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["jumlah_tampil"], 2)
        self.assertEqual(
            {row["kategori"] for row in response.context["rows"]},
            {"Rendah"},
        )

    def test_dataset_filter_applies_sleep_minimum_and_stress_maximum(self):
        response = self.client.get(
            reverse("dataset"),
            {"durasi_min": "8", "stres_max": "6"},
        )

        self.assertEqual(response.status_code, 200)
        rows = response.context["rows"]
        self.assertEqual(len(rows), 18)
        self.assertTrue(all(row["durasi_tidur"] >= 8 for row in rows))
        self.assertTrue(all(row["stres"] <= 6 for row in rows))

    def test_original_csv_download_is_an_attachment(self):
        response = self.client.get(reverse("unduh_dataset"))

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            'attachment; filename="Sleep_health_and_lifestyle_dataset.csv"',
            response["Content-Disposition"],
        )
