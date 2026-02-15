"""
Vessel Inspection Agent
=======================
Agent cerdas untuk memeriksa kelayakan dan keselamatan kapal.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Any, Dict, List

from agents.base_agent import BaseAgent, Desire
from config import RiskLevel, SYSTEM_CONFIG


class VesselInspectionAgent(BaseAgent):
    """
    Agent pemeriksa kondisi dan kelayakan kapal.
    
    Fungsi utama:
    - Memeriksa kondisi fisik kapal (mesin, lambung)
    - Memverifikasi kelengkapan peralatan keselamatan
    - Memeriksa sertifikasi dan dokumen kapal
    - Mengevaluasi kesiapan kru
    """

    def __init__(self):
        super().__init__(
            nama="Vessel Inspection Agent",
            deskripsi="Memeriksa kelayakan dan keselamatan kapal sebelum berlayar"
        )

    def _init_desires(self):
        self.desires = [
            Desire(id="D-V1", deskripsi="Memastikan kapal laik laut", prioritas=10),
            Desire(id="D-V2", deskripsi="Memverifikasi peralatan keselamatan lengkap", prioritas=9),
            Desire(id="D-V3", deskripsi="Memastikan kru berkualifikasi", prioritas=8),
        ]

    def perceive(self, environment: Dict) -> None:
        """Amati data kapal."""
        kapal = environment.get("kapal", {})

        self.update_belief("nama_kapal", kapal.get("nama", "Unknown"))
        self.update_belief("usia_kapal", kapal.get("usia_kapal", 0))
        self.update_belief("kondisi_mesin", kapal.get("kondisi_mesin_persen", 0))
        self.update_belief("kondisi_lambung", kapal.get("kondisi_lambung_persen", 0))
        self.update_belief("sertifikat_laik", kapal.get("sertifikat_laik_laut", False))
        self.update_belief("kapasitas", kapal.get("kapasitas_penumpang", 0))
        self.update_belief("jumlah_penumpang", kapal.get("jumlah_penumpang", 0))
        self.update_belief("jumlah_crew", kapal.get("jumlah_crew", 0))

        # Peralatan keselamatan
        peralatan = kapal.get("peralatan", {})
        self.update_belief("life_jacket", peralatan.get("jumlah_life_jacket", 0))
        self.update_belief("life_raft", peralatan.get("jumlah_life_raft", 0))
        self.update_belief("ada_epirb", peralatan.get("ada_epirb", False))
        self.update_belief("ada_radio", peralatan.get("ada_radio_komunikasi", False))
        self.update_belief("ada_gps", peralatan.get("ada_gps", False))
        self.update_belief("ada_radar", peralatan.get("ada_radar", False))
        self.update_belief("ada_p3k", peralatan.get("ada_first_aid_kit", False))
        self.update_belief("ada_flare", peralatan.get("ada_flare", False))
        self.update_belief("kondisi_peralatan", peralatan.get("kondisi_persen", 0))

        # Kru
        self.update_belief("crew_terlatih_persen", kapal.get("crew_terlatih_persen", 0))
        self.update_belief("nakhoda_bersertifikat", kapal.get("nakhoda_bersertifikat", False))

    def deliberate(self) -> List[str]:
        """Evaluasi kelayakan kapal."""
        rekomendasi = []
        skor_risiko = 0.0

        nama = self.beliefs.get("nama_kapal", Desire()).value or "Unknown"

        # --- Sertifikat Kelayakan ---
        if not self.beliefs.get("sertifikat_laik", Desire()).value:
            skor_risiko += 25
            self.add_alert(f"🚨 KRITIS: Kapal {nama} TIDAK memiliki sertifikat kelaikan!")
            rekomendasi.append("LARANG berlayar - sertifikat kelaikan tidak valid")
        else:
            rekomendasi.append(f"✅ Sertifikat kelaikan kapal {nama} valid")

        # --- Kondisi Mesin ---
        mesin = self.beliefs.get("kondisi_mesin", Desire()).value or 0
        if mesin < 50:
            skor_risiko += 20
            self.add_alert(f"🚨 Kondisi mesin kritis: {mesin}%")
            rekomendasi.append("LARANG berlayar - mesin perlu perbaikan mayor")
        elif mesin < 70:
            skor_risiko += 10
            self.add_alert(f"⚠️ Kondisi mesin kurang baik: {mesin}%")
            rekomendasi.append("Perbaiki mesin sebelum pelayaran jarak jauh")
        else:
            rekomendasi.append(f"✅ Kondisi mesin baik: {mesin}%")

        # --- Kondisi Lambung ---
        lambung = self.beliefs.get("kondisi_lambung", Desire()).value or 0
        if lambung < 60:
            skor_risiko += 15
            self.add_alert(f"🚨 Kondisi lambung buruk: {lambung}%")
            rekomendasi.append("Lakukan perbaikan lambung segera")
        elif lambung < 75:
            skor_risiko += 8
            self.add_alert(f"⚠️ Kondisi lambung perlu perhatian: {lambung}%")

        # --- Life Jacket ---
        lj = self.beliefs.get("life_jacket", Desire()).value or 0
        penumpang = self.beliefs.get("jumlah_penumpang", Desire()).value or 0
        crew = self.beliefs.get("jumlah_crew", Desire()).value or 0
        total_orang = penumpang + crew

        if total_orang > 0:
            rasio_lj = lj / total_orang
            if rasio_lj < 1.0:
                skor_risiko += 20
                self.add_alert(f"🚨 KRITIS: Life jacket KURANG! {lj} untuk {total_orang} orang")
                rekomendasi.append(f"LARANG berlayar - butuh minimal {total_orang} life jacket")
            elif rasio_lj < SYSTEM_CONFIG.min_rasio_life_jacket:
                skor_risiko += 5
                self.add_alert(f"⚠️ Life jacket: {lj} untuk {total_orang} orang (rasio {rasio_lj:.1f})")
                rekomendasi.append(f"Tambahkan life jacket hingga rasio 1.2x")
            else:
                rekomendasi.append(f"✅ Life jacket mencukupi: {lj} untuk {total_orang} orang")

        # --- Peralatan Keselamatan Lainnya ---
        peralatan_wajib = {
            "ada_epirb": ("EPIRB (Emergency Beacon)", 5),
            "ada_radio": ("Radio Komunikasi VHF", 8),
            "ada_gps": ("GPS/Navigasi", 5),
            "ada_p3k": ("Kotak P3K", 3),
            "ada_flare": ("Signal Flare", 3),
        }

        peralatan_kurang = []
        for key, (nama_alat, bobot) in peralatan_wajib.items():
            if not self.beliefs.get(key, Desire()).value:
                skor_risiko += bobot
                peralatan_kurang.append(nama_alat)

        if peralatan_kurang:
            self.add_alert(f"⚠️ Peralatan keselamatan tidak lengkap: {', '.join(peralatan_kurang)}")
            rekomendasi.append(f"Lengkapi peralatan: {', '.join(peralatan_kurang)}")
        else:
            rekomendasi.append("✅ Peralatan keselamatan lengkap")

        # --- Kapasitas Penumpang ---
        kapasitas = self.beliefs.get("kapasitas", Desire()).value or 0
        if kapasitas > 0 and penumpang > kapasitas:
            skor_risiko += 20
            self.add_alert(f"🚨 KRITIS: OVERLOAD! {penumpang}/{kapasitas} penumpang")
            rekomendasi.append(f"LARANG berlayar - kurangi {penumpang - kapasitas} penumpang")
        elif kapasitas > 0:
            pct = (penumpang / kapasitas) * 100
            rekomendasi.append(f"✅ Kapasitas penumpang: {penumpang}/{kapasitas} ({pct:.0f}%)")

        # --- Kru ---
        crew_terlatih = self.beliefs.get("crew_terlatih_persen", Desire()).value or 0
        if crew_terlatih < 50:
            skor_risiko += 10
            self.add_alert(f"⚠️ Hanya {crew_terlatih:.0f}% kru terlatih keselamatan")
            rekomendasi.append("Tingkatkan pelatihan keselamatan kru")
        elif crew_terlatih < SYSTEM_CONFIG.min_crew_terlatih_pct:
            skor_risiko += 5
            rekomendasi.append(f"Kru terlatih: {crew_terlatih:.0f}% (target: {SYSTEM_CONFIG.min_crew_terlatih_pct}%)")

        if not self.beliefs.get("nakhoda_bersertifikat", Desire()).value:
            skor_risiko += 15
            self.add_alert("🚨 Nakhoda tidak memiliki sertifikasi yang valid!")
            rekomendasi.append("LARANG berlayar - nakhoda harus bersertifikat")

        # --- Usia Kapal ---
        usia = self.beliefs.get("usia_kapal", Desire()).value or 0
        if usia > SYSTEM_CONFIG.max_usia_kapal_tahun:
            skor_risiko += 8
            self.add_alert(f"⚠️ Kapal berusia {usia} tahun (batas: {SYSTEM_CONFIG.max_usia_kapal_tahun})")
            rekomendasi.append("Lakukan inspeksi menyeluruh - kapal sudah tua")

        self.hasil_analisis = {
            "skor_risiko_kapal": min(100, skor_risiko),
            "risk_level": self.get_risk_level(min(100, skor_risiko)).value,
        }

        return rekomendasi

    def act(self) -> Dict[str, Any]:
        """Eksekusi keputusan inspeksi kapal."""
        skor = self.hasil_analisis.get("skor_risiko_kapal", 0)
        level = self.get_risk_level(skor)

        if level in (RiskLevel.KRITIS, RiskLevel.TINGGI):
            keputusan = "TIDAK_LAIK_LAUT"
            self.status = self.status.ALERT
        elif level == RiskLevel.SEDANG:
            keputusan = "LAIK_DENGAN_CATATAN"
            self.status = self.status.MONITORING
        else:
            keputusan = "LAIK_LAUT"
            self.status = self.status.AKTIF

        return {
            "keputusan_kapal": keputusan,
            "skor_risiko": skor,
            "level_risiko": level.value,
            "jumlah_alert": len(self.alerts),
            "detail_analisis": self.hasil_analisis,
        }
