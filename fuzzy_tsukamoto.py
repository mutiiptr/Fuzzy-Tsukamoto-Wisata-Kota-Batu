#!/usr/bin/env python3
"""
Core AI Engine: Sistem Pendukung Keputusan Rekomendasi Wisata Kota Batu
Metode: Logika Fuzzy Tsukamoto (Fuzzifikasi -> Inferensi 27 Rule -> Defuzzifikasi Rata-Rata Terbobot)

Mata Kuliah : Artificial Intelligence (Kelas A) - Project Pengganti UAS
Dosen       : Hani Nurhayati, M.T.
Kelompok 8  :
  1. Mutiara Putri Faradilla (NIM: 240605110113)
  2. Vanya Nyssa Maulida     (NIM: 240605110104)
Program Studi Teknik Informatika, UIN Maulana Malik Ibrahim Malang
"""

from __future__ import annotations
import csv
import heapq
import os
from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_CSV = os.path.join(BASE_DIR, "dataset_wisata_batu.csv")
DISTANCE_CSV = os.path.join(BASE_DIR, "matriks_jarak_batu.csv")

# Faktor reduksi gangguan hujan untuk destinasi Indoor (75% terlindung atap/gedung)
INDOOR_WEATHER_FACTOR = 0.25


@dataclass
class Destination:
    id: str
    nama: str
    kategori: str
    tipe: str
    jam_buka: str
    jam_tutup: str
    durasi_menit: int
    tiket_weekday_rp: int
    tiket_weekend_rp: int
    parkir_motor_rp: int
    parkir_mobil_rp: int
    latitude: float
    longitude: float
    golden_time_window: str
    indoor: bool
    keterangan: str

    @property
    def is_hub(self) -> bool:
        return self.id in ("Stasiun_Malang", "Hotel_Batu")


@dataclass
class FuzzyRule:
    code: str
    cuaca: str      # Cerah | Gerimis | Lebat
    biaya: str      # Hemat | Sedang | Mahal
    jarak: str      # Dekat | Sedang | Jauh
    output: str     # Layak | Kurang_Layak


# =====================================================================
# 1. DEFINISI 27 BASIS ATURAN (FUZZY RULE BASE)
# =====================================================================
def build_rules() -> List[FuzzyRule]:
    """
    Membangun 27 aturan lengkap (3 x 3 x 3) IF-THEN Metode Fuzzy Tsukamoto.
    Setiap kombinasi (Cuaca Efektif, Rasio Biaya, Jarak Tempuh) terpetakan ke
    himpunan output monoton: 'Layak' atau 'Kurang_Layak'.
    """
    cuaca_terms = ["Cerah", "Gerimis", "Lebat"]
    biaya_terms = ["Hemat", "Sedang", "Mahal"]
    jarak_terms = ["Dekat", "Sedang", "Jauh"]

    rules: List[FuzzyRule] = []
    idx = 1
    for c in cuaca_terms:
        for b in biaya_terms:
            for j in jarak_terms:
                # Logika kepakaran domain wisata Kota Batu:
                if c == "Cerah":
                    if b == "Hemat":
                        out = "Layak"
                    elif b == "Sedang":
                        out = "Layak" if j in ("Dekat", "Sedang") else "Kurang_Layak"
                    else:  # Mahal
                        out = "Layak" if j == "Dekat" else "Kurang_Layak"
                elif c == "Gerimis":
                    if b == "Hemat":
                        out = "Layak" if j in ("Dekat", "Sedang") else "Kurang_Layak"
                    elif b == "Sedang":
                        out = "Layak" if j == "Dekat" else "Kurang_Layak"
                    else:  # Mahal
                        out = "Kurang_Layak"
                else:  # Lebat (gangguan hujan efektif tinggi pada area terbuka)
                    out = "Kurang_Layak"

                rules.append(FuzzyRule(
                    code=f"R{idx}",
                    cuaca=c,
                    biaya=b,
                    jarak=j,
                    output=out
                ))
                idx += 1
    return rules


RULES: List[FuzzyRule] = build_rules()


# =====================================================================
# 2. FUNGSI KEANGGOTAAN (FUZZIFIKASI) & INVERS MONOTON TSUKAMOTO
# =====================================================================
def fuzzify_cuaca(x: float) -> Dict[str, float]:
    """
    Variabel X1: Gangguan Cuaca / Curah Hujan Efektif (0 - 20 mm/jam)
    - Cerah   : Bahu kiri  [0, 2, 10]
    - Gerimis : Segitiga   [2, 10, 18]
    - Lebat   : Bahu kanan [10, 18, 20]
    """
    x = max(0.0, min(20.0, float(x)))

    # Cerah
    if x <= 2.0:
        cerah = 1.0
    elif x < 10.0:
        cerah = (10.0 - x) / 8.0
    else:
        cerah = 0.0

    # Gerimis
    if x <= 2.0 or x >= 18.0:
        gerimis = 0.0
    elif x <= 10.0:
        gerimis = (x - 2.0) / 8.0
    else:
        gerimis = (18.0 - x) / 8.0

    # Lebat
    if x <= 10.0:
        lebat = 0.0
    elif x < 18.0:
        lebat = (x - 10.0) / 8.0
    else:
        lebat = 1.0

    return {
        "Cerah": round(cerah, 6),
        "Gerimis": round(gerimis, 6),
        "Lebat": round(lebat, 6),
    }


def fuzzify_biaya(x: float) -> Dict[str, float]:
    """
    Variabel X2: Rasio Biaya Kunjungan terhadap Anggaran (0 - 100 %)
    - Hemat  : Bahu kiri  [0, 20, 50]
    - Sedang : Segitiga   [20, 50, 80]
    - Mahal  : Bahu kanan [50, 80, 100]
    """
    x = max(0.0, min(100.0, float(x)))

    # Hemat
    if x <= 20.0:
        hemat = 1.0
    elif x < 50.0:
        hemat = (50.0 - x) / 30.0
    else:
        hemat = 0.0

    # Sedang
    if x <= 20.0 or x >= 80.0:
        sedang = 0.0
    elif x <= 50.0:
        sedang = (x - 20.0) / 30.0
    else:
        sedang = (80.0 - x) / 30.0

    # Mahal
    if x <= 50.0:
        mahal = 0.0
    elif x < 80.0:
        mahal = (x - 50.0) / 30.0
    else:
        mahal = 1.0

    return {
        "Hemat": round(hemat, 6),
        "Sedang": round(sedang, 6),
        "Mahal": round(mahal, 6),
    }


def fuzzify_jarak(x: float) -> Dict[str, float]:
    """
    Variabel X3: Jarak Tempuh dari Lokasi Wisatawan (0 - 25 km)
    - Dekat  : Bahu kiri  [0, 2, 10]
    - Sedang : Segitiga   [2, 10, 20]
    - Jauh   : Bahu kanan [10, 20, 25]
    """
    x = max(0.0, min(25.0, float(x)))

    # Dekat
    if x <= 2.0:
        dekat = 1.0
    elif x < 10.0:
        dekat = (10.0 - x) / 8.0
    else:
        dekat = 0.0

    # Sedang
    if x <= 2.0 or x >= 20.0:
        sedang = 0.0
    elif x <= 10.0:
        sedang = (x - 2.0) / 8.0
    else:
        sedang = (20.0 - x) / 10.0

    # Jauh
    if x <= 10.0:
        jauh = 0.0
    elif x < 20.0:
        jauh = (x - 10.0) / 10.0
    else:
        jauh = 1.0

    return {
        "Dekat": round(dekat, 6),
        "Sedang": round(sedang, 6),
        "Jauh": round(jauh, 6),
    }


def inverse_tsukamoto(output_label: str, alpha: float) -> float:
    """
    Invers Fungsi Keanggotaan Output Monoton (Skor Kelayakan Z: 0 - 100):
    - Layak (Monoton Naik pada [40, 100]):
        mu_Layak(z) = (z - 40) / 60  ==>  z = 40 + 60 * alpha
    - Kurang_Layak (Monoton Turun pada [0, 60]):
        mu_Kurang(z) = (60 - z) / 60 ==>  z = 60 - 60 * alpha
    """
    alpha = max(0.0, min(1.0, float(alpha)))
    if output_label == "Layak":
        return 40.0 + 60.0 * alpha
    return 60.0 - 60.0 * alpha


def classify_score(score: float) -> str:
    """Klasifikasi linguistik hasil skor akhir crisp Z (0 - 100)."""
    if score >= 70.0:
        return "Sangat Direkomendasikan"
    elif score >= 50.0:
        return "Cukup Direkomendasikan"
    return "Kurang Direkomendasikan"


# =====================================================================
# 3. MESIN INFERENSI & DEFUZZIFIKASI FUZZY TSUKAMOTO
# =====================================================================
def evaluate_tsukamoto(cuaca_efektif: float, rasio_biaya: float, jarak_km: float) -> Dict:
    """
    Menjalankan tahapan lengkap Metode Fuzzy Tsukamoto:
    1. Fuzzifikasi ketiga variabel crisp input
    2. Inferensi 27 aturan menggunakan operator MIN (AND) & invers monoton z_i
    3. Defuzzifikasi Rata-Rata Terbobot: Z = sum(alpha_i * z_i) / sum(alpha_i)
    """
    x1 = round(max(0.0, min(20.0, float(cuaca_efektif))), 4)
    x2 = round(max(0.0, min(100.0, float(rasio_biaya))), 4)
    x3 = round(max(0.0, min(25.0, float(jarak_km))), 4)

    mu_cuaca = fuzzify_cuaca(x1)
    mu_biaya = fuzzify_biaya(x2)
    mu_jarak = fuzzify_jarak(x3)

    active_rules = []
    all_rules_trace = []
    sum_alpha = 0.0
    sum_alpha_z = 0.0

    for r in RULES:
        mc = mu_cuaca[r.cuaca]
        mb = mu_biaya[r.biaya]
        mj = mu_jarak[r.jarak]
        alpha = min(mc, mb, mj)
        z_i = inverse_tsukamoto(r.output, alpha)
        alpha_z = alpha * z_i

        trace_item = {
            "code": r.code,
            "condition": f"IF Cuaca {r.cuaca} AND Biaya {r.biaya} AND Jarak {r.jarak} THEN {r.output.replace('_', ' ')}",
            "cuaca_term": r.cuaca,
            "biaya_term": r.biaya,
            "jarak_term": r.jarak,
            "output_term": r.output,
            "mu_cuaca": round(mc, 4),
            "mu_biaya": round(mb, 4),
            "mu_jarak": round(mj, 4),
            "alpha": round(alpha, 4),
            "z_i": round(z_i, 4),
            "alpha_x_z": round(alpha_z, 4),
        }
        all_rules_trace.append(trace_item)

        if alpha > 0.0:
            active_rules.append(trace_item)
            sum_alpha += alpha
            sum_alpha_z += alpha_z

    final_z = (sum_alpha_z / sum_alpha) if sum_alpha > 0 else 50.0
    final_z_rounded = round(final_z, 2)

    return {
        "inputs": {
            "cuaca_efektif_mm": x1,
            "rasio_biaya_persen": x2,
            "jarak_km": x3,
        },
        "memberships": {
            "cuaca": mu_cuaca,
            "biaya": mu_biaya,
            "jarak": mu_jarak,
        },
        "active_rules": active_rules,
        "active_rule_count": len(active_rules),
        "sum_alpha": round(sum_alpha, 4),
        "sum_alpha_z": round(sum_alpha_z, 4),
        "score_z": final_z_rounded,
        "kategori_rekomendasi": classify_score(final_z_rounded),
    }


# =====================================================================
# 4. PEMUATAN DATASET & PENCARIAN JARAK TERPENDEK KOTA BATU
# =====================================================================
def load_destinations(csv_path: str = DATASET_CSV) -> Dict[str, Destination]:
    destinations: Dict[str, Destination] = {}
    with open(csv_path, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            dest = Destination(
                id=row["id"].strip(),
                nama=row["nama_destinasi"].strip(),
                kategori=row["kategori"].strip(),
                tipe=row["tipe"].strip(),
                jam_buka=row["jam_buka"].strip(),
                jam_tutup=row["jam_tutup"].strip(),
                durasi_menit=int(row["durasi_menit"]),
                tiket_weekday_rp=int(row["tiket_weekday_rp"]),
                tiket_weekend_rp=int(row["tiket_weekend_rp"]),
                parkir_motor_rp=int(row["parkir_motor_rp"]),
                parkir_mobil_rp=int(row["parkir_mobil_rp"]),
                latitude=float(row["latitude"]),
                longitude=float(row["longitude"]),
                golden_time_window=row["golden_time_window"].strip(),
                indoor=row["indoor"].strip().lower() == "true",
                keterangan=row["keterangan"].strip(),
            )
            destinations[dest.id] = dest
    return destinations


def load_distance_graph(csv_path: str = DISTANCE_CSV) -> Dict[str, List[Tuple[str, float, int]]]:
    graph: Dict[str, List[Tuple[str, float, int]]] = {}
    with open(csv_path, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            u = row["asal"].strip()
            v = row["tujuan"].strip()
            waktu = int(row["waktu_menit"])
            jarak = float(row["jarak_km"])
            graph.setdefault(u, []).append((v, jarak, waktu))
            graph.setdefault(v, []).append((u, jarak, waktu))
    return graph


def shortest_distances_from(
    origin: str,
    graph: Dict[str, List[Tuple[str, float, int]]]
) -> Dict[str, Tuple[float, int]]:
    """Dijkstra untuk mencari (jarak_km, waktu_menit) terpendek dari titik asal."""
    dist_map: Dict[str, Tuple[float, int]] = {origin: (0.0, 0)}
    pq: List[Tuple[float, int, str]] = [(0.0, 0, origin)]

    while pq:
        d_km, d_min, u = heapq.heappop(pq)
        if d_km > dist_map.get(u, (float("inf"), 0))[0]:
            continue
        for v, w_km, w_min in graph.get(u, []):
            nd_km = round(d_km + w_km, 2)
            nd_min = d_min + w_min
            if nd_km < dist_map.get(v, (float("inf"), 0))[0]:
                dist_map[v] = (nd_km, nd_min)
                heapq.heappush(pq, (nd_km, nd_min, v))
    return dist_map


def is_open_at(jam_buka: str, jam_tutup: str, jam_sekarang: str) -> bool:
    def to_min(s: str) -> int:
        h, m = map(int, s.split(":"))
        return h * 60 + m

    now_m = to_min(jam_sekarang)
    open_m = to_min(jam_buka)
    close_m = to_min(jam_tutup)
    return open_m <= now_m <= close_m


# =====================================================================
# 5. SISTEM REKOMENDASI SELURUH DESTINASI WISATA KOTA BATU
# =====================================================================
def recommend_destinations(
    curah_hujan_mm: float = 2.0,
    budget_rp: int = 200000,
    lokasi_awal: str = "Hotel_Batu",
    hari: str = "weekday",
    kendaraan: str = "mobil",
    jam_kunjungan: str = "13:00",
    hanya_buka: bool = False,
) -> Dict:
    destinations = load_destinations()
    graph = load_distance_graph()
    dist_lookup = shortest_distances_from(lokasi_awal, graph)

    budget_safe = max(10000, int(budget_rp))
    rain_actual = max(0.0, min(20.0, float(curah_hujan_mm)))

    results = []
    for dest_id, d in destinations.items():
        if d.is_hub:
            continue

        tiket = d.tiket_weekend_rp if hari.lower() == "weekend" else d.tiket_weekday_rp
        parkir = d.parkir_motor_rp if kendaraan.lower() == "motor" else d.parkir_mobil_rp
        total_biaya = tiket + parkir

        jarak_km, waktu_tempuh_menit = dist_lookup.get(dest_id, (10.0, 25))
        cuaca_efektif = rain_actual * INDOOR_WEATHER_FACTOR if d.indoor else rain_actual
        rasio_biaya = min(100.0, (total_biaya / budget_safe) * 100.0)
        buka_sekarang = is_open_at(d.jam_buka, d.jam_tutup, jam_kunjungan)

        if hanya_buka and not buka_sekarang:
            continue

        fuzzy_eval = evaluate_tsukamoto(
            cuaca_efektif=cuaca_efektif,
            rasio_biaya=rasio_biaya,
            jarak_km=jarak_km,
        )

        results.append({
            "id": d.id,
            "nama": d.nama,
            "kategori": d.kategori,
            "tipe": d.tipe,
            "indoor": d.indoor,
            "jam_buka": d.jam_buka,
            "jam_tutup": d.jam_tutup,
            "buka_sekarang": buka_sekarang,
            "durasi_menit": d.durasi_menit,
            "golden_time_window": d.golden_time_window,
            "latitude": d.latitude,
            "longitude": d.longitude,
            "keterangan": d.keterangan,
            "tiket_rp": tiket,
            "parkir_rp": parkir,
            "total_biaya_rp": total_biaya,
            "dalam_budget": total_biaya <= budget_safe,
            "jarak_km": jarak_km,
            "waktu_tempuh_menit": waktu_tempuh_menit,
            "curah_hujan_aktual_mm": rain_actual,
            "cuaca_efektif_mm": round(cuaca_efektif, 2),
            "rasio_biaya_persen": round(rasio_biaya, 2),
            "fuzzy": fuzzy_eval,
        })

    # Urutkan berdasarkan Skor Fuzzy Z tertinggi, lalu jarak terdekat
    results.sort(key=lambda item: (-item["fuzzy"]["score_z"], item["jarak_km"]))
    for rank_idx, item in enumerate(results, start=1):
        item["rank"] = rank_idx

    return {
        "meta": {
            "metode": "Fuzzy Logic Tsukamoto",
            "lokasi_awal": lokasi_awal,
            "curah_hujan_mm": rain_actual,
            "budget_rp": budget_safe,
            "hari": hari,
            "kendaraan": kendaraan,
            "jam_kunjungan": jam_kunjungan,
            "jumlah_destinasi": len(results),
        },
        "recommendations": results,
    }


if __name__ == "__main__":
    print("=" * 76)
    print("SPK REKOMENDASI WISATA KOTA BATU - METODE FUZZY TSUKAMOTO (KELOMPOK 8)")
    print("=" * 76)

    for label, hujan in [("SKENARIO 1: CUACA CERAH (1 mm/jam)", 1.0),
                         ("SKENARIO 2: HUJAN DERAS (16 mm/jam)", 16.0)]:
        print(f"\n>>> {label} | Budget: Rp 300.000 | Lokasi Awal: Hotel_Batu")
        rec = recommend_destinations(curah_hujan_mm=hujan, budget_rp=300000, lokasi_awal="Hotel_Batu")
        print(f"{'Rank':<5} {'Destinasi':<42} {'Tipe':<8} {'Biaya':<10} {'Jarak':<8} {'Skor Z':<8} {'Kategori'}")
        print("-" * 105)
        for r in rec["recommendations"][:6]:
            tipe_ruang = "Indoor" if r["indoor"] else "Outdoor"
            print(
                f"#{r['rank']:<4} {r['nama'][:40]:<42} {tipe_ruang:<8} "
                f"Rp{r['total_biaya_rp']:<8,} {r['jarak_km']:<5}km  "
                f"{r['fuzzy']['score_z']:<7.2f} {r['fuzzy']['kategori_rekomendasi']}"
            )
