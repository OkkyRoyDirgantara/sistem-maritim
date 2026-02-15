"""
Emergency Response Agent
========================
Agent cerdas untuk kesiapan dan respons tanggap darurat.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Any, Dict, List

from agents.base_agent import BaseAgent, Desire
from config import RiskLevel
from knowledge_base.maritime_rules import PROSEDUR_KESELAMATAN
from models.risk import EmergencyPlan


class EmergencyResponseAgent(BaseAgent):
    """
    Agent tanggap darurat.
    
    Fungsi utama:
    - Mengevaluasi kesiapan darurat kapal
    - Memastikan prosedur darurat tersedia
    - Memverifikasi kemampuan komunikasi darurat
    - Menyiapkan rencana evakuasi
    """

    def __init__(self):
        super().__init__(
            nama="Emergency Response Agent",
            deskripsi="Mengelola kesiapan dan respons tanggap darurat"
        )
        self.emergency_plan = EmergencyPlan()

    def _init_desires(self):
        self.desires = [
            Desire(id="D-E1", deskripsi="Sistem komunikasi darurat siap", prioritas=10),
            Desire(id="D-E2", deskripsi="Prosedur evakuasi tersedia dan dipahami", prioritas=9),
            Desire(id="D-E3", deskripsi="Titik evakuasi terdekat teridentifikasi", prioritas=8),
            Desire(id="D-E4", deskripsi="Kontak darurat tersedia dan teruji", prioritas=8),
        ]

    def perceive(self, environment: Dict) -> None:
        """Amati kesiapan darurat."""
        darurat = environment.get("darurat", {})
        kapal = environment.get("kapal", {})
        peralatan = kapal.get("peralatan", {})

        # Komunikasi
        self.update_belief("ada_radio_vhf", peralatan.get("ada_radio_komunikasi", False))
        self.update_belief("ada_epirb", peralatan.get("ada_epirb", False))
        self.update_belief("radio_teruji", darurat.get("radio_teruji", False))
        self.update_belief("ada_handphone_darurat", darurat.get("ada_handphone_darurat", False))

        # Evakuasi
        self.update_belief("ada_life_raft", peralatan.get("jumlah_life_raft", 0) > 0)
        self.update_belief("jumlah_life_raft", peralatan.get("jumlah_life_raft", 0))
        self.update_belief("ada_flare", peralatan.get("ada_flare", False))
        self.update_belief("ada_p3k", peralatan.get("ada_first_aid_kit", False))

        # Kesiapan kru
        self.update_belief("crew_latihan_darurat", darurat.get("crew_latihan_darurat", False))
        self.update_belief("prosedur_darurat_tersedia", darurat.get("prosedur_darurat_tersedia", False))
        self.update_belief("drill_terakhir", darurat.get("drill_terakhir", "tidak pernah"))

        # Lokasi
        self.update_belief("jarak_ke_pelabuhan_nm", darurat.get("jarak_ke_pelabuhan_nm", 999))
        self.update_belief("jarak_ke_shelter_nm", darurat.get("jarak_ke_shelter_nm", 999))
        self.update_belief("coverage_sinyal", darurat.get("coverage_sinyal", False))

    def deliberate(self) -> List[str]:
        """Evaluasi kesiapan darurat."""
        rekomendasi = []
        skor_risiko = 0.0

        # --- Komunikasi Darurat ---
        ada_radio = self.beliefs.get("ada_radio_vhf", Desire()).value or False
        ada_epirb = self.beliefs.get("ada_epirb", Desire()).value or False
        radio_teruji = self.beliefs.get("radio_teruji", Desire()).value or False

        if not ada_radio:
            skor_risiko += 25
            self.add_alert("🚨 KRITIS: Tidak ada radio VHF untuk komunikasi darurat!")
            rekomendasi.append("LARANG berlayar tanpa radio VHF")
        elif not radio_teruji:
            skor_risiko += 10
            self.add_alert("⚠️ Radio VHF belum diuji sebelum keberangkatan")
            rekomendasi.append("Uji radio VHF dengan stasiun pantai sebelum berangkat")
        else:
            rekomendasi.append("✅ Radio VHF tersedia dan teruji")

        if not ada_epirb:
            skor_risiko += 10
            self.add_alert("⚠️ EPIRB tidak tersedia")
            rekomendasi.append("Pasang EPIRB (Emergency Position Indicating Radio Beacon)")
        else:
            rekomendasi.append("✅ EPIRB tersedia")

        # --- Peralatan Evakuasi ---
        ada_raft = self.beliefs.get("ada_life_raft", Desire()).value or False
        ada_flare = self.beliefs.get("ada_flare", Desire()).value or False
        ada_p3k = self.beliefs.get("ada_p3k", Desire()).value or False

        if not ada_raft:
            skor_risiko += 15
            self.add_alert("🚨 Tidak ada life raft!")
            rekomendasi.append("Sediakan life raft yang memadai")
        else:
            rekomendasi.append("✅ Life raft tersedia")

        if not ada_flare:
            skor_risiko += 5
            rekomendasi.append("Sediakan signal flare untuk keadaan darurat")

        if not ada_p3k:
            skor_risiko += 5
            rekomendasi.append("Sediakan kotak P3K lengkap")

        # --- Kesiapan Kru ---
        crew_latihan = self.beliefs.get("crew_latihan_darurat", Desire()).value or False
        prosedur_ada = self.beliefs.get("prosedur_darurat_tersedia", Desire()).value or False

        if not crew_latihan:
            skor_risiko += 15
            self.add_alert("⚠️ Kru belum menjalani latihan tanggap darurat")
            rekomendasi.append("Kru wajib mengikuti pelatihan tanggap darurat")
        else:
            rekomendasi.append("✅ Kru telah terlatih tanggap darurat")

        if not prosedur_ada:
            skor_risiko += 10
            self.add_alert("⚠️ Prosedur darurat tidak tersedia di kapal")
            rekomendasi.append("Siapkan dan tempelkan prosedur darurat di area terlihat")

        # --- Proximity ke Bantuan ---
        jarak_pelabuhan = self.beliefs.get("jarak_ke_pelabuhan_nm", Desire()).value or 999
        coverage = self.beliefs.get("coverage_sinyal", Desire()).value or False

        if jarak_pelabuhan > 20:
            skor_risiko += 10
            self.add_alert(f"⚠️ Jarak ke pelabuhan terdekat: {jarak_pelabuhan} NM (jauh)")
            rekomendasi.append("Pastikan cadangan BBM dan supply darurat memadai")
        elif jarak_pelabuhan > 10:
            skor_risiko += 5
            rekomendasi.append(f"Pelabuhan terdekat: {jarak_pelabuhan} NM")

        if not coverage:
            skor_risiko += 8
            self.add_alert("⚠️ Area minim sinyal komunikasi")
            rekomendasi.append("Gunakan radio VHF dan EPIRB sebagai backup komunikasi")

        # Siapkan emergency plan
        self.emergency_plan.titik_evakuasi = [
            "Dermaga Pulau Padar (terdekat)",
            "Dermaga Pulau Rinca - Loh Buaya",
            "Pelabuhan Labuan Bajo",
        ]
        self.emergency_plan.langkah_langkah = PROSEDUR_KESELAMATAN.get(
            "darurat_kapal_tenggelam", []
        )

        self.hasil_analisis = {
            "skor_risiko_darurat": min(100, skor_risiko),
            "risk_level": self.get_risk_level(min(100, skor_risiko)).value,
            "komunikasi_siap": ada_radio and radio_teruji,
            "evakuasi_siap": ada_raft and ada_flare,
        }

        return rekomendasi

    def act(self) -> Dict[str, Any]:
        """Eksekusi kesiapan darurat."""
        skor = self.hasil_analisis.get("skor_risiko_darurat", 0)
        level = self.get_risk_level(skor)

        if level in (RiskLevel.KRITIS, RiskLevel.TINGGI):
            keputusan = "TIDAK_SIAP_DARURAT"
            self.status = self.status.ALERT
        elif level == RiskLevel.SEDANG:
            keputusan = "PERLU_PERBAIKAN"
            self.status = self.status.MONITORING
        else:
            keputusan = "SIAP_DARURAT"
            self.status = self.status.AKTIF

        return {
            "keputusan_darurat": keputusan,
            "skor_risiko": skor,
            "level_risiko": level.value,
            "jumlah_alert": len(self.alerts),
            "emergency_plan": {
                "kontak_darurat": self.emergency_plan.kontak_darurat,
                "titik_evakuasi": self.emergency_plan.titik_evakuasi,
                "waktu_respons_estimasi": f"{self.emergency_plan.waktu_respons_estimasi_menit} menit",
            },
            "detail_analisis": self.hasil_analisis,
        }
