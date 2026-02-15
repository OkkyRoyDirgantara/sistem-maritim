"""
Weather Monitoring Agent
========================
Agent cerdas untuk memantau dan menganalisis kondisi cuaca maritim.
Mencegah pelayaran dalam kondisi cuaca berbahaya.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Any, Dict, List

from agents.base_agent import BaseAgent, Desire
from config import RiskLevel, SYSTEM_CONFIG, WeatherCondition, SeaState
from knowledge_base.maritime_rules import BATAS_CUACA_BERLAYAR
from knowledge_base.padar_strait import CUACA_BULANAN_LABUAN_BAJO


class WeatherMonitoringAgent(BaseAgent):
    """
    Agent pemantau cuaca maritim.
    
    Fungsi utama:
    - Memantau kondisi cuaca dan laut secara real-time
    - Mengevaluasi kelayakan cuaca untuk berlayar
    - Memberikan peringatan dini jika cuaca memburuk
    - Merekomendasikan penundaan/pembatalan jika berbahaya
    """

    def __init__(self):
        super().__init__(
            nama="Weather Monitoring Agent",
            deskripsi="Memantau kondisi cuaca dan laut untuk keselamatan pelayaran"
        )

    def _init_desires(self):
        self.desires = [
            Desire(id="D-W1", deskripsi="Memastikan cuaca aman untuk berlayar", prioritas=10),
            Desire(id="D-W2", deskripsi="Mendeteksi perubahan cuaca berbahaya", prioritas=9),
            Desire(id="D-W3", deskripsi="Memberikan peringatan dini", prioritas=8),
        ]

    def perceive(self, environment: Dict) -> None:
        """Amati data cuaca dari environment."""
        cuaca = environment.get("cuaca", {})

        self.update_belief("kecepatan_angin", cuaca.get("kecepatan_angin_knot", 0))
        self.update_belief("tinggi_gelombang", cuaca.get("tinggi_gelombang_m", 0))
        self.update_belief("jarak_pandang", cuaca.get("jarak_pandang_nm", 10))
        self.update_belief("kecepatan_arus", cuaca.get("kecepatan_arus_knot", 0))
        self.update_belief("kondisi_cuaca", cuaca.get("kondisi", "CERAH"))
        self.update_belief("kondisi_laut", cuaca.get("kondisi_laut", "TENANG"))
        self.update_belief("curah_hujan", cuaca.get("curah_hujan_mm", 0))
        self.update_belief("bulan", cuaca.get("bulan", "Juni"))
        self.update_belief("suhu_air", cuaca.get("suhu_air_celsius", 28))
        self.update_belief("pasang_surut", cuaca.get("pasang_surut_status", "pasang"))

    def deliberate(self) -> List[str]:
        """Evaluasi kondisi cuaca dan tentukan aksi."""
        rekomendasi = []
        skor_risiko = 0.0

        # --- Evaluasi Angin ---
        angin = self.beliefs.get("kecepatan_angin", Desire()).value or 0
        batas_angin = BATAS_CUACA_BERLAYAR["angin"]

        if angin > batas_angin["bahaya"]["max_knot"]:
            skor_risiko += 35
            self.add_alert(f"🚨 KRITIS: Angin {angin} knot - BADAI! Dilarang berlayar!")
            self.add_intention("I-W1", "BATALKAN_PELAYARAN", {"alasan": "badai"})
            rekomendasi.append("BATALKAN semua pelayaran - kondisi badai")
        elif angin > batas_angin["waspada"]["max_knot"]:
            skor_risiko += 25
            self.add_alert(f"⚠️ BAHAYA: Angin {angin} knot - sangat kencang")
            rekomendasi.append("TUNDA pelayaran hingga angin mereda")
        elif angin > batas_angin["aman"]["max_knot"]:
            skor_risiko += 12
            self.add_alert(f"⚠️ WASPADA: Angin {angin} knot - kencang")
            rekomendasi.append("Tingkatkan kewaspadaan, pantau perkembangan angin")
        else:
            rekomendasi.append(f"✅ Angin {angin} knot - kondisi aman")

        # --- Evaluasi Gelombang ---
        gelombang = self.beliefs.get("tinggi_gelombang", Desire()).value or 0
        batas_gel = BATAS_CUACA_BERLAYAR["gelombang"]

        if gelombang > batas_gel["bahaya"]["max_meter"]:
            skor_risiko += 35
            self.add_alert(f"🚨 KRITIS: Gelombang {gelombang}m - sangat tinggi!")
            rekomendasi.append("BATALKAN pelayaran - gelombang berbahaya")
        elif gelombang > batas_gel["waspada"]["max_meter"]:
            skor_risiko += 25
            self.add_alert(f"⚠️ BAHAYA: Gelombang {gelombang}m - tinggi")
            rekomendasi.append("TUNDA pelayaran, gelombang di atas batas aman")
        elif gelombang > batas_gel["aman"]["max_meter"]:
            skor_risiko += 10
            self.add_alert(f"⚠️ WASPADA: Gelombang {gelombang}m")
            rekomendasi.append("Perhatikan gelombang, gunakan rute terlindung")
        else:
            rekomendasi.append(f"✅ Gelombang {gelombang}m - kondisi aman")

        # --- Evaluasi Jarak Pandang ---
        pandang = self.beliefs.get("jarak_pandang", Desire()).value or 10
        batas_pandang = BATAS_CUACA_BERLAYAR["jarak_pandang"]

        if pandang < batas_pandang["bahaya"]["min_nm"]:
            skor_risiko += 15
            self.add_alert(f"🚨 Jarak pandang {pandang} NM - sangat buruk!")
            rekomendasi.append("JANGAN berlayar - visibility terlalu rendah")
        elif pandang < batas_pandang["waspada"]["min_nm"]:
            skor_risiko += 10
            self.add_alert(f"⚠️ Jarak pandang {pandang} NM - terbatas")
            rekomendasi.append("Kurangi kecepatan, aktifkan semua lampu navigasi")

        # --- Evaluasi Arus ---
        arus = self.beliefs.get("kecepatan_arus", Desire()).value or 0
        batas_arus = BATAS_CUACA_BERLAYAR["arus"]

        if arus > batas_arus["bahaya"]["max_knot"]:
            skor_risiko += 15
            self.add_alert(f"🚨 Arus {arus} knot - sangat kuat di Selat Padar!")
            rekomendasi.append("HINDARI Selat Padar - gunakan rute alternatif")
        elif arus > batas_arus["waspada"]["max_knot"]:
            skor_risiko += 8
            self.add_alert(f"⚠️ Arus {arus} knot - kuat")
            rekomendasi.append("Hati-hati dengan arus, terutama di area penyempitan selat")

        # --- Evaluasi Musiman ---
        bulan = self.beliefs.get("bulan", Desire()).value or ""
        data_bulan = CUACA_BULANAN_LABUAN_BAJO.get(bulan, {})
        if data_bulan.get("risiko") == "TINGGI":
            skor_risiko += 5
            self.add_alert(f"⚠️ Bulan {bulan} adalah musim berisiko tinggi di Labuan Bajo")
            rekomendasi.append(f"Bulan {bulan}: {data_bulan.get('catatan', 'Risiko tinggi')}")

        # Simpan hasil
        self.hasil_analisis = {
            "skor_risiko_cuaca": min(100, skor_risiko),
            "risk_level": self.get_risk_level(min(100, skor_risiko)).value,
            "detail": {
                "angin_knot": angin,
                "gelombang_m": gelombang,
                "jarak_pandang_nm": pandang,
                "arus_knot": arus,
            },
        }

        return rekomendasi

    def act(self) -> Dict[str, Any]:
        """Eksekusi aksi berdasarkan deliberasi."""
        skor = self.hasil_analisis.get("skor_risiko_cuaca", 0)
        level = self.get_risk_level(skor)

        keputusan = "AMAN_BERLAYAR"
        if level == RiskLevel.KRITIS:
            keputusan = "LARANG_BERLAYAR"
            self.status = self.status.ALERT
        elif level == RiskLevel.TINGGI:
            keputusan = "TUNDA_PELAYARAN"
            self.status = self.status.ALERT
        elif level == RiskLevel.SEDANG:
            keputusan = "BERLAYAR_WASPADA"
            self.status = self.status.MONITORING
        else:
            self.status = self.status.AKTIF

        return {
            "keputusan_cuaca": keputusan,
            "skor_risiko": skor,
            "level_risiko": level.value,
            "jumlah_alert": len(self.alerts),
            "detail_analisis": self.hasil_analisis,
        }
