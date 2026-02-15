"""
Passenger Safety Agent
======================
Agent cerdas untuk manajemen keselamatan penumpang.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Any, Dict, List

from agents.base_agent import BaseAgent, Desire
from config import RiskLevel


class PassengerSafetyAgent(BaseAgent):
    """
    Agent keselamatan penumpang.
    
    Fungsi utama:
    - Memastikan safety briefing dilakukan (multi-bahasa)
    - Memverifikasi semua penumpang mendapat life jacket
    - Memantau kondisi penumpang selama pelayaran
    - Memberikan perhatian khusus untuk penumpang asing
    """

    def __init__(self):
        super().__init__(
            nama="Passenger Safety Agent",
            deskripsi="Mengelola keselamatan penumpang sebelum dan selama pelayaran"
        )

    def _init_desires(self):
        self.desires = [
            Desire(id="D-P1", deskripsi="Semua penumpang mendapat safety briefing", prioritas=10),
            Desire(id="D-P2", deskripsi="Semua penumpang memiliki life jacket", prioritas=10),
            Desire(id="D-P3", deskripsi="Penumpang asing mendapat briefing multi-bahasa", prioritas=9),
            Desire(id="D-P4", deskripsi="Kapasitas penumpang tidak terlampaui", prioritas=10),
        ]

    def perceive(self, environment: Dict) -> None:
        """Amati data penumpang."""
        penumpang = environment.get("penumpang", {})
        kapal = environment.get("kapal", {})

        self.update_belief("jumlah_penumpang", penumpang.get("jumlah_total", 0))
        self.update_belief("penumpang_asing", penumpang.get("jumlah_asing", 0))
        self.update_belief("penumpang_anak", penumpang.get("jumlah_anak", 0))
        self.update_belief("penumpang_lansia", penumpang.get("jumlah_lansia", 0))
        self.update_belief("safety_briefing_done", penumpang.get("safety_briefing_done", False))
        self.update_belief("briefing_multibahasa", penumpang.get("briefing_multibahasa", False))
        self.update_belief("semua_pakai_life_jacket", penumpang.get("semua_pakai_life_jacket", False))
        self.update_belief("manifest_tercatat", penumpang.get("manifest_tercatat", False))
        self.update_belief("info_darurat_diberikan", penumpang.get("info_darurat_diberikan", False))

        # Data kapal terkait
        self.update_belief("kapasitas_kapal", kapal.get("kapasitas_penumpang", 0))
        self.update_belief("life_jacket_tersedia", kapal.get("peralatan", {}).get("jumlah_life_jacket", 0))
        self.update_belief("nationalitas_asing", penumpang.get("nationalitas_asing", []))

    def deliberate(self) -> List[str]:
        """Evaluasi keselamatan penumpang."""
        rekomendasi = []
        skor_risiko = 0.0

        jumlah = self.beliefs.get("jumlah_penumpang", Desire()).value or 0
        asing = self.beliefs.get("penumpang_asing", Desire()).value or 0
        anak = self.beliefs.get("penumpang_anak", Desire()).value or 0
        lansia = self.beliefs.get("penumpang_lansia", Desire()).value or 0
        kapasitas = self.beliefs.get("kapasitas_kapal", Desire()).value or 0

        # --- Kapasitas ---
        if kapasitas > 0 and jumlah > kapasitas:
            skor_risiko += 30
            self.add_alert(f"🚨 KRITIS: Overload! {jumlah}/{kapasitas} penumpang")
            rekomendasi.append(f"TOLAK {jumlah - kapasitas} penumpang sebelum keberangkatan")
        elif kapasitas > 0 and jumlah > kapasitas * 0.9:
            skor_risiko += 5
            rekomendasi.append(f"Kapasitas hampir penuh: {jumlah}/{kapasitas}")

        # --- Safety Briefing ---
        if not self.beliefs.get("safety_briefing_done", Desire()).value:
            skor_risiko += 15
            self.add_alert("🚨 Safety briefing BELUM dilakukan!")
            rekomendasi.append("WAJIB lakukan safety briefing sebelum berangkat")
            self.add_intention("I-P1", "LAKUKAN_SAFETY_BRIEFING", {})
        else:
            rekomendasi.append("✅ Safety briefing telah dilakukan")

        # --- Briefing Multi-bahasa untuk WNA ---
        if asing > 0:
            nat_asing = self.beliefs.get("nationalitas_asing", Desire()).value or []
            nat_str = ", ".join(nat_asing) if nat_asing else "tidak diketahui"

            if not self.beliefs.get("briefing_multibahasa", Desire()).value:
                skor_risiko += 12
                self.add_alert(f"⚠️ {asing} penumpang asing ({nat_str}) BELUM dapat briefing multi-bahasa")
                rekomendasi.append(f"Lakukan safety briefing dalam bahasa Inggris/bahasa WNA")
                rekomendasi.append(f"  → Relevansi kasus KM Putri Sakinah: 4 WN Spanyol korban")
            else:
                rekomendasi.append(f"✅ Briefing multi-bahasa untuk {asing} penumpang asing")

        # --- Life Jacket ---
        if not self.beliefs.get("semua_pakai_life_jacket", Desire()).value:
            skor_risiko += 20
            self.add_alert("🚨 TIDAK semua penumpang mengenakan life jacket!")
            rekomendasi.append("WAJIB semua penumpang mengenakan life jacket sebelum berangkat")
            self.add_intention("I-P2", "DISTRIBUSI_LIFE_JACKET", {})
        else:
            rekomendasi.append("✅ Semua penumpang mengenakan life jacket")

        # --- Manifest Penumpang ---
        if not self.beliefs.get("manifest_tercatat", Desire()).value:
            skor_risiko += 8
            self.add_alert("⚠️ Manifest penumpang belum tercatat lengkap")
            rekomendasi.append("Catat manifest penumpang lengkap sebelum berangkat")
        else:
            rekomendasi.append("✅ Manifest penumpang tercatat")

        # --- Kelompok Rentan ---
        if anak > 0:
            skor_risiko += 3
            rekomendasi.append(f"Perhatian khusus: {anak} penumpang anak-anak di atas kapal")
            rekomendasi.append("  → Pastikan life jacket anak tersedia dan terpasang")
        if lansia > 0:
            skor_risiko += 3
            rekomendasi.append(f"Perhatian khusus: {lansia} penumpang lansia di atas kapal")

        # --- Info Darurat ---
        if not self.beliefs.get("info_darurat_diberikan", Desire()).value:
            skor_risiko += 5
            rekomendasi.append("Berikan info prosedur darurat dan titik kumpul kepada semua penumpang")

        self.hasil_analisis = {
            "skor_risiko_penumpang": min(100, skor_risiko),
            "risk_level": self.get_risk_level(min(100, skor_risiko)).value,
            "jumlah_penumpang": jumlah,
            "penumpang_asing": asing,
            "kelompok_rentan": anak + lansia,
        }

        return rekomendasi

    def act(self) -> Dict[str, Any]:
        """Eksekusi keputusan keselamatan penumpang."""
        skor = self.hasil_analisis.get("skor_risiko_penumpang", 0)
        level = self.get_risk_level(skor)

        if level == RiskLevel.KRITIS:
            keputusan = "HENTIKAN_BOARDING"
            self.status = self.status.ALERT
        elif level == RiskLevel.TINGGI:
            keputusan = "TUNDA_KEBERANGKATAN"
            self.status = self.status.ALERT
        elif level == RiskLevel.SEDANG:
            keputusan = "PENUHI_PERSYARATAN_DULU"
            self.status = self.status.MONITORING
        else:
            keputusan = "PENUMPANG_SIAP"
            self.status = self.status.AKTIF

        return {
            "keputusan_penumpang": keputusan,
            "skor_risiko": skor,
            "level_risiko": level.value,
            "jumlah_alert": len(self.alerts),
            "detail_analisis": self.hasil_analisis,
        }
