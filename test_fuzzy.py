#!/usr/bin/env python3
"""
Formal Automated Unit Testing Suite - Metode Fuzzy Tsukamoto
Mata Kuliah: Artificial Intelligence | Kelompok 8 (Kelas A)
"""

import unittest
from fuzzy_tsukamoto import (
    RULES,
    evaluate_tsukamoto,
    fuzzify_biaya,
    fuzzify_cuaca,
    fuzzify_jarak,
    inverse_tsukamoto,
    load_destinations,
    recommend_destinations,
)


class TestFuzzyTsukamotoWisataBatu(unittest.TestCase):
    def test_01_rule_base_completeness(self):
        """Pastikan terdapat tepat 27 aturan unik (3 x 3 x 3)."""
        self.assertEqual(len(RULES), 27)
        combos = {(r.cuaca, r.biaya, r.jarak) for r in RULES}
        self.assertEqual(len(combos), 27)

    def test_02_membership_partition_of_unity(self):
        """Derajat keanggotaan berada di [0, 1] dan titik transisi berjumlah 1.0."""
        for x in [0, 2, 4, 6, 10, 14, 18, 20]:
            m = fuzzify_cuaca(x)
            self.assertAlmostEqual(sum(m.values()), 1.0, places=5)
        for x in [0, 20, 35, 50, 65, 80, 100]:
            m = fuzzify_biaya(x)
            self.assertAlmostEqual(sum(m.values()), 1.0, places=5)
        for x in [0, 2, 6, 10, 15, 20, 25]:
            m = fuzzify_jarak(x)
            self.assertAlmostEqual(sum(m.values()), 1.0, places=5)

    def test_03_monotonic_tsukamoto_inverse(self):
        """Pastikan fungsi output Layak monoton naik dan Kurang_Layak monoton turun."""
        self.assertAlmostEqual(inverse_tsukamoto("Layak", 0.0), 40.0)
        self.assertAlmostEqual(inverse_tsukamoto("Layak", 0.5), 70.0)
        self.assertAlmostEqual(inverse_tsukamoto("Layak", 1.0), 100.0)
        self.assertAlmostEqual(inverse_tsukamoto("Kurang_Layak", 0.0), 60.0)
        self.assertAlmostEqual(inverse_tsukamoto("Kurang_Layak", 0.5), 30.0)
        self.assertAlmostEqual(inverse_tsukamoto("Kurang_Layak", 1.0), 0.0)

    def test_04_manual_calculation_verification(self):
        """
        Verifikasi presisi 100% terhadap perhitungan manual:
        Input: X1 = 4.0 mm/jam, X2 = 35.0 %, X3 = 6.0 km
        - Cuaca(4.0) : Cerah = (10-4)/8 = 0.75, Gerimis = (4-2)/8 = 0.25
        - Biaya(35.0): Hemat = (50-35)/30 = 0.50, Sedang = (35-20)/30 = 0.50
        - Jarak(6.0) : Dekat = (10-6)/8 = 0.50, Sedang = (6-2)/8 = 0.50
        8 aturan aktif:
          1. R1  (Cerah, Hemat, Dekat -> Layak)        : alpha=0.50, z=40+30=70.0  -> az=35.0
          2. R2  (Cerah, Hemat, Sedang -> Layak)       : alpha=0.50, z=40+30=70.0  -> az=35.0
          3. R4  (Cerah, Sedang, Dekat -> Layak)       : alpha=0.50, z=40+30=70.0  -> az=35.0
          4. R5  (Cerah, Sedang, Sedang -> Layak)      : alpha=0.50, z=40+30=70.0  -> az=35.0
          5. R10 (Gerimis, Hemat, Dekat -> Layak)      : alpha=0.25, z=40+15=55.0  -> az=13.75
          6. R11 (Gerimis, Hemat, Sedang -> Layak)     : alpha=0.25, z=40+15=55.0  -> az=13.75
          7. R13 (Gerimis, Sedang, Dekat -> Layak)     : alpha=0.25, z=40+15=55.0  -> az=13.75
          8. R14 (Gerimis, Sedang, Sedang -> KrngLayak): alpha=0.25, z=60-15=45.0  -> az=11.25
        Total sum_alpha = 2.00 + 1.00 = 3.00
        Total sum_alpha_z = 140.0 + 41.25 + 11.25 = 192.50
        Z = 192.50 / 3.00 = 64.1666... -> 64.17
        """
        res = evaluate_tsukamoto(cuaca_efektif=4.0, rasio_biaya=35.0, jarak_km=6.0)
        self.assertEqual(res["active_rule_count"], 8)
        self.assertAlmostEqual(res["sum_alpha"], 3.0, places=4)
        self.assertAlmostEqual(res["sum_alpha_z"], 192.5, places=4)
        self.assertAlmostEqual(res["score_z"], 64.17, places=2)

    def test_05_extreme_best_and_worst_conditions(self):
        """Kondisi ideal menghasilkan Z=100, kondisi terburuk menghasilkan Z=0."""
        best = evaluate_tsukamoto(cuaca_efektif=1.0, rasio_biaya=10.0, jarak_km=1.5)
        worst = evaluate_tsukamoto(cuaca_efektif=19.0, rasio_biaya=90.0, jarak_km=22.0)
        self.assertAlmostEqual(best["score_z"], 100.0, places=2)
        self.assertAlmostEqual(worst["score_z"], 0.0, places=2)

    def test_06_indoor_beats_outdoor_in_heavy_rain(self):
        """Saat hujan deras (16 mm/jam), destinasi Indoor wajib mengungguli Outdoor."""
        rec = recommend_destinations(curah_hujan_mm=16.0, budget_rp=300000, lokasi_awal="Hotel_Batu")
        items = {r["id"]: r for r in rec["recommendations"]}
        self.assertGreater(
            items["Museum_Angkut"]["fuzzy"]["score_z"],
            items["Paralayang_Batu"]["fuzzy"]["score_z"],
        )
        self.assertGreater(
            items["Brawijaya_Oleh_Oleh"]["fuzzy"]["score_z"],
            items["Coban_Rondo"]["fuzzy"]["score_z"],
        )

    def test_07_dataset_integrity(self):
        """Dataset memiliki 14 titik lokasi (12 wisata + 2 hub)."""
        dests = load_destinations()
        self.assertEqual(len(dests), 14)
        non_hubs = [d for d in dests.values() if not d.is_hub]
        self.assertEqual(len(non_hubs), 12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
