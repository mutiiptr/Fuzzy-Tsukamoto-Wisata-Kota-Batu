#!/usr/bin/env python3
"""
Backend REST API & Web Server Mandiri - SPK Wisata Kota Batu (Fuzzy Tsukamoto)
Mata Kuliah: Artificial Intelligence | Kelompok 8 (Kelas A)
Menggunakan pustaka standar Python (http.server) - Zero External Dependency.
"""

import json
import os
import urllib.parse
from http.server import HTTPServer, SimpleHTTPRequestHandler

from fuzzy_tsukamoto import (
    RULES,
    evaluate_tsukamoto,
    load_destinations,
    recommend_destinations,
)

PORT = 8080
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class FuzzyWisataAPIHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def _send_json(self, payload: dict, status_code: int = 200):
        body = json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _serve_html(self, filename: str):
        html_path = os.path.join(BASE_DIR, filename)
        if not os.path.exists(html_path):
            self.send_error(404, f"Berkas {filename} tidak ditemukan.")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        with open(html_path, "rb") as f:
            self.wfile.write(f.read())

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/gui"):
            self._serve_html("fuzzy_wisata_gui.html")
            return
        if parsed.path == "/flyer":
            self._serve_html("flyer_uas_kelompok8.html")
            return
        if parsed.path == "/api/destinations":
            dests = load_destinations()
            data = [vars(d) for d in dests.values()]
            self._send_json({"status": "success", "total": len(data), "data": data})
            return
        if parsed.path == "/api/rules":
            data = [vars(r) for r in RULES]
            self._send_json({"status": "success", "total": len(data), "rules": data})
            return
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except Exception as exc:
            self._send_json({"status": "error", "message": f"JSON tidak valid: {exc}"}, 400)
            return

        if parsed.path == "/api/recommend":
            res = recommend_destinations(
                curah_hujan_mm=float(payload.get("curah_hujan_mm", 2.0)),
                budget_rp=int(payload.get("budget_rp", 250000)),
                lokasi_awal=str(payload.get("lokasi_awal", "Hotel_Batu")),
                hari=str(payload.get("hari", "weekday")),
                kendaraan=str(payload.get("kendaraan", "mobil")),
                jam_kunjungan=str(payload.get("jam_kunjungan", "13:00")),
                hanya_buka=bool(payload.get("hanya_buka", False)),
            )
            self._send_json({"status": "success", **res})
            return

        if parsed.path == "/api/calculate":
            res = evaluate_tsukamoto(
                cuaca_efektif=float(payload.get("cuaca_efektif", 4.0)),
                rasio_biaya=float(payload.get("rasio_biaya", 35.0)),
                jarak_km=float(payload.get("jarak_km", 4.0)),
            )
            self._send_json({"status": "success", "result": res})
            return

        self._send_json({"status": "error", "message": "Endpoint tidak ditemukan"}, 404)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


def main():
    print("=" * 70)
    print("🚀 SERVER SPK WISATA KOTA BATU - METODE FUZZY TSUKAMOTO (KELOMPOK 8)")
    print(f"🌐 Web Aplikasi Utama : http://localhost:{PORT}/gui")
    print(f"📄 Flyer 1 Halaman    : http://localhost:{PORT}/flyer")
    print(f"📚 API Rekomendasi    : POST http://localhost:{PORT}/api/recommend")
    print(f"🧮 API Hitung Manual  : POST http://localhost:{PORT}/api/calculate")
    print("=" * 70)
    server = HTTPServer(("0.0.0.0", PORT), FuzzyWisataAPIHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
        server.server_close()


if __name__ == "__main__":
    main()
