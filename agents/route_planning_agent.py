"""
Route Planning Agent
====================
Agent cerdas untuk perencanaan dan evaluasi rute pelayaran.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import math
from typing import Any, Dict, List

from agents.base_agent import BaseAgent, Desire
from config import RiskLevel
from knowledge_base.padar_strait import (
    TITIK_BAHAYA_SELAT_PADAR,
    RUTE_WISATA_LABUAN_BAJO,
    INFO_SELAT_PADAR,
)


class RoutePlanningAgent(BaseAgent):
    """
    Agent perencana rute pelayaran.
    
    Fungsi utama:
    - Menganalisis risiko rute berdasarkan kondisi terkini
    - Mendeteksi titik-titik bahaya di sepanjang rute
    - Merekomendasikan rute alternatif yang lebih aman
    - Menghitung estimasi waktu dengan mempertimbangkan kondisi
    """

    def __init__(self):
        super().__init__(
            nama="Route Planning Agent",
            deskripsi="Merencanakan dan mengevaluasi keamanan rute pelayaran"
        )

    def _init_desires(self):
        self.desires = [
            Desire(id="D-R1", deskripsi="Menemukan rute teraman", prioritas=10),
            Desire(id="D-R2", deskripsi="Menghindari titik berbahaya", prioritas=9),
            Desire(id="D-R3", deskripsi="Menyediakan rute alternatif", prioritas=7),
        ]

    def perceive(self, environment: Dict) -> None:
        """Amati data rute dan kondisi perairan."""
        rute = environment.get("rute", {})
        cuaca = environment.get("cuaca", {})

        self.update_belief("rute_tujuan", rute.get("tujuan", "Pulau Padar"))
        self.update_belief("melewati_selat_padar", rute.get("melewati_selat_padar", True))
        self.update_belief("waktu_keberangkatan", rute.get("waktu_keberangkatan", "08:00"))

        # Kondisi relevan untuk rute
        self.update_belief("kecepatan_arus", cuaca.get("kecepatan_arus_knot", 0))
        self.update_belief("tinggi_gelombang", cuaca.get("tinggi_gelombang_m", 0))
        self.update_belief("jarak_pandang", cuaca.get("jarak_pandang_nm", 10))
        self.update_belief("kecepatan_angin", cuaca.get("kecepatan_angin_knot", 0))
        self.update_belief("bulan", cuaca.get("bulan", "Juni"))
        self.update_belief("pasang_surut", cuaca.get("pasang_surut_status", "pasang"))

        # Posisi kapal
        self.update_belief("latitude", rute.get("latitude", -8.45))
        self.update_belief("longitude", rute.get("longitude", 119.88))

    def deliberate(self) -> List[str]:
        """Evaluasi keamanan rute."""
        rekomendasi = []
        skor_risiko = 0.0

        tujuan = self.beliefs.get("rute_tujuan", Desire()).value or ""
        melewati_padar = self.beliefs.get("melewati_selat_padar", Desire()).value or False
        arus = self.beliefs.get("kecepatan_arus", Desire()).value or 0
        gelombang = self.beliefs.get("tinggi_gelombang", Desire()).value or 0

        # --- Evaluasi Selat Padar ---
        if melewati_padar:
            skor_risiko += 15  # Base risk karena selat padar
            self.add_alert("⚠️ Rute melewati Selat Padar - area berisiko tinggi")

            # Arus kuat di Selat Padar
            if arus > 4.0:
                skor_risiko += 25
                self.add_alert(f"🚨 Arus sangat kuat di Selat Padar: {arus} knot")
                rekomendasi.append("JANGAN melewati Selat Padar - arus terlalu kuat")
                self.add_intention("I-R1", "RUTE_ALTERNATIF",
                                   {"alasan": "arus_kuat_selat_padar"})
            elif arus > 3.0:
                skor_risiko += 15
                self.add_alert(f"⚠️ Arus kuat di Selat Padar: {arus} knot")
                rekomendasi.append("Pertimbangkan rute alternatif menghindari Selat Padar")
            elif arus > 2.0:
                skor_risiko += 8
                rekomendasi.append("Hati-hati saat melewati Selat Padar, arus cukup kuat")

            # Gelombang di selat
            if gelombang > 2.0:
                skor_risiko += 15
                self.add_alert(f"🚨 Gelombang tinggi di area selat: {gelombang}m")
                rekomendasi.append("Hindari Selat Padar - gelombang berbahaya")

        # --- Evaluasi Titik Bahaya ---
        lat = self.beliefs.get("latitude", Desire()).value or 0
        lon = self.beliefs.get("longitude", Desire()).value or 0

        titik_dekat = self._cek_titik_bahaya(lat, lon)
        if titik_dekat:
            for titik in titik_dekat:
                skor_risiko += 5
                self.add_alert(f"⚠️ Dekat titik bahaya: {titik['nama']} ({titik['jarak_nm']:.1f} NM)")
            rekomendasi.append(f"Waspada: {len(titik_dekat)} titik bahaya di sekitar rute")

        # --- Evaluasi Waktu ---
        pasang = self.beliefs.get("pasang_surut", Desire()).value or ""
        if pasang == "surut" and melewati_padar:
            skor_risiko += 8
            self.add_alert("⚠️ Kondisi surut di Selat Padar - arus lebih kuat")
            rekomendasi.append("Saat surut, arus Selat Padar lebih kuat. Hati-hati.")

        # --- Rute Alternatif ---
        if skor_risiko > 40 and melewati_padar:
            alternatif = self._cari_rute_alternatif(tujuan)
            if alternatif:
                rekomendasi.append(f"📌 RUTE ALTERNATIF: {alternatif['nama']}")
                rekomendasi.append(f"   Jarak: {alternatif['jarak_nm']} NM, "
                                   f"Waktu: {alternatif['waktu_tempuh_jam']} jam")
                rekomendasi.append(f"   Kesulitan: {alternatif['level_kesulitan']}")
            else:
                rekomendasi.append("Tidak ada rute alternatif tersedia - pertimbangkan TUNDA")
        elif not melewati_padar:
            rekomendasi.append("✅ Rute tidak melewati Selat Padar - risiko rute lebih rendah")

        self.hasil_analisis = {
            "skor_risiko_rute": min(100, skor_risiko),
            "risk_level": self.get_risk_level(min(100, skor_risiko)).value,
            "melewati_selat_padar": melewati_padar,
            "titik_bahaya_terdekat": len(titik_dekat) if titik_dekat else 0,
        }

        return rekomendasi

    def act(self) -> Dict[str, Any]:
        """Eksekusi keputusan rute."""
        skor = self.hasil_analisis.get("skor_risiko_rute", 0)
        level = self.get_risk_level(skor)

        if level in (RiskLevel.KRITIS, RiskLevel.TINGGI):
            keputusan = "GANTI_RUTE"
            self.status = self.status.ALERT
        elif level == RiskLevel.SEDANG:
            keputusan = "RUTE_DITERIMA_DENGAN_CATATAN"
            self.status = self.status.MONITORING
        else:
            keputusan = "RUTE_AMAN"
            self.status = self.status.AKTIF

        return {
            "keputusan_rute": keputusan,
            "skor_risiko": skor,
            "level_risiko": level.value,
            "jumlah_alert": len(self.alerts),
            "detail_analisis": self.hasil_analisis,
        }

    def _cek_titik_bahaya(self, lat: float, lon: float) -> List[Dict]:
        """Cek titik bahaya terdekat dari posisi."""
        terdekat = []
        for titik in TITIK_BAHAYA_SELAT_PADAR:
            jarak = self._hitung_jarak_nm(lat, lon, titik.latitude, titik.longitude)
            if jarak < titik.radius_bahaya_nm * 3:
                terdekat.append({
                    "nama": titik.nama,
                    "jenis": titik.jenis,
                    "jarak_nm": jarak,
                    "deskripsi": titik.deskripsi,
                })
        return terdekat

    def _cari_rute_alternatif(self, tujuan: str) -> Dict:
        """Cari rute alternatif yang tidak melewati Selat Padar."""
        for rute in RUTE_WISATA_LABUAN_BAJO:
            if not rute.melewati_selat_padar:
                return {
                    "nama": rute.nama,
                    "jarak_nm": rute.jarak_nm,
                    "waktu_tempuh_jam": rute.waktu_tempuh_jam,
                    "level_kesulitan": rute.level_kesulitan,
                }
        return {}

    @staticmethod
    def _hitung_jarak_nm(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Hitung jarak dalam nautical miles (simplified Haversine)."""
        R_NM = 3440.065  # Radius bumi dalam NM
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (math.sin(dlat / 2) ** 2 +
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
             math.sin(dlon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R_NM * c
