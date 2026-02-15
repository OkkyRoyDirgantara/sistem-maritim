"""
Agent Orchestrator
==================
Koordinator utama yang mengelola semua intelligent agent
dan menghasilkan keputusan akhir terintegrasi.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Any, Dict, List

from config import RiskLevel, SYSTEM_CONFIG
from models.risk import RiskAssessment
from agents.weather_agent import WeatherMonitoringAgent
from agents.vessel_inspection_agent import VesselInspectionAgent
from agents.route_planning_agent import RoutePlanningAgent
from agents.passenger_safety_agent import PassengerSafetyAgent
from agents.emergency_response_agent import EmergencyResponseAgent
from knowledge_base.incident_data import INSIDEN_KM_PUTRI_SAKINAH


class AgentOrchestrator:
    """
    Orchestrator yang mengkoordinasikan semua intelligent agent.
    
    Proses:
    1. Menerima data environment (cuaca, kapal, rute, penumpang, darurat)
    2. Menjalankan semua agent secara paralel
    3. Mengintegrasikan hasil dari semua agent
    4. Menghasilkan keputusan akhir dan rekomendasi terintegrasi
    """

    def __init__(self):
        # Inisialisasi semua agent
        self.agents = {
            "cuaca": WeatherMonitoringAgent(),
            "kapal": VesselInspectionAgent(),
            "rute": RoutePlanningAgent(),
            "penumpang": PassengerSafetyAgent(),
            "darurat": EmergencyResponseAgent(),
        }
        self.bobot = SYSTEM_CONFIG.bobot_risiko
        self.hasil_lengkap: Dict[str, Any] = {}

    def jalankan_semua_agent(self, environment: Dict) -> Dict[str, Any]:
        """
        Jalankan semua agent dan integrasikan hasilnya.
        
        Args:
            environment: Data lingkungan lengkap.
            
        Returns:
            Dictionary berisi hasil terintegrasi dari semua agent.
        """
        hasil_per_agent = {}

        # Jalankan setiap agent
        for nama, agent in self.agents.items():
            hasil_per_agent[nama] = agent.run(environment)

        # Integrasikan hasil
        risk_assessment = self._integrasikan_hasil(hasil_per_agent)

        # Buat keputusan akhir
        keputusan_akhir = self._buat_keputusan_akhir(risk_assessment, hasil_per_agent)

        # Kumpulkan semua rekomendasi
        semua_rekomendasi = self._kumpulkan_rekomendasi(hasil_per_agent)

        # Kumpulkan semua alert
        semua_alert = self._kumpulkan_alert(hasil_per_agent)

        # Analisis relevansi dengan insiden KM Putri Sakinah
        analisis_relevansi = self._analisis_relevansi_insiden(hasil_per_agent)

        self.hasil_lengkap = {
            "risk_assessment": {
                "skor_total": risk_assessment.skor_total,
                "level": risk_assessment.level.value,
                "keputusan": risk_assessment.keputusan,
                "alasan": risk_assessment.alasan_keputusan,
            },
            "keputusan_akhir": keputusan_akhir,
            "hasil_per_agent": hasil_per_agent,
            "semua_alert": semua_alert,
            "semua_rekomendasi": semua_rekomendasi,
            "faktor_risiko_tertinggi": [
                {"nama": f.nama, "skor": f.skor, "kategori": f.kategori}
                for f in risk_assessment.get_faktor_tertinggi(3)
            ],
            "analisis_relevansi_insiden": analisis_relevansi,
        }

        return self.hasil_lengkap

    def _integrasikan_hasil(self, hasil: Dict) -> RiskAssessment:
        """Integrasikan skor risiko dari semua agent."""
        assessment = RiskAssessment()

        # Mapping agent -> skor risiko
        mapping = {
            "cuaca": ("Kondisi Cuaca & Laut", "cuaca"),
            "kapal": ("Kondisi & Kelayakan Kapal", "kapal"),
            "rute": ("Keamanan Rute Pelayaran", "rute"),
            "penumpang": ("Keselamatan Penumpang", "penumpang"),
            "darurat": ("Kesiapan Tanggap Darurat", "darurat"),
        }

        for agent_key, (nama, kategori) in mapping.items():
            agent_hasil = hasil.get(agent_key, {}).get("hasil", {})
            skor = agent_hasil.get("skor_risiko", 0)
            bobot = self.bobot.get(kategori, 0.2)
            level = agent_hasil.get("level_risiko", "RENDAH")

            assessment.tambah_faktor(
                nama=nama,
                kategori=kategori,
                skor=skor,
                bobot=bobot,
                deskripsi=f"Risiko {nama}: {level}",
                rekomendasi=f"Lihat detail agent {agent_key}",
            )

        assessment.hitung_skor_total()
        return assessment

    def _buat_keputusan_akhir(self, assessment: RiskAssessment,
                               hasil: Dict) -> Dict[str, Any]:
        """Buat keputusan akhir pelayaran."""
        # Cek apakah ada agent yang memberikan keputusan KRITIS
        ada_kritis = False
        alasan_kritis = []

        keputusan_map = {
            "cuaca": hasil.get("cuaca", {}).get("hasil", {}).get("keputusan_cuaca", ""),
            "kapal": hasil.get("kapal", {}).get("hasil", {}).get("keputusan_kapal", ""),
            "rute": hasil.get("rute", {}).get("hasil", {}).get("keputusan_rute", ""),
            "penumpang": hasil.get("penumpang", {}).get("hasil", {}).get("keputusan_penumpang", ""),
            "darurat": hasil.get("darurat", {}).get("hasil", {}).get("keputusan_darurat", ""),
        }

        for agent, keputusan in keputusan_map.items():
            if keputusan in ("LARANG_BERLAYAR", "BATALKAN_PELAYARAN",
                           "TIDAK_LAIK_LAUT", "HENTIKAN_BOARDING", "TIDAK_SIAP_DARURAT"):
                ada_kritis = True
                alasan_kritis.append(f"Agent {agent}: {keputusan}")

        if ada_kritis or assessment.level == RiskLevel.KRITIS:
            keputusan_final = "🚫 PELAYARAN DILARANG / DIBATALKAN"
            status = "DITOLAK"
            warna = "merah"
        elif assessment.level == RiskLevel.TINGGI:
            keputusan_final = "⏸️ PELAYARAN HARUS DITUNDA"
            status = "DITUNDA"
            warna = "oranye"
        elif assessment.level == RiskLevel.SEDANG:
            keputusan_final = "⚠️ PELAYARAN DIIZINKAN DENGAN SYARAT"
            status = "BERSYARAT"
            warna = "kuning"
        else:
            keputusan_final = "✅ PELAYARAN DIIZINKAN"
            status = "DISETUJUI"
            warna = "hijau"

        return {
            "keputusan": keputusan_final,
            "status": status,
            "warna": warna,
            "skor_risiko_total": assessment.skor_total,
            "level_risiko": assessment.level.value,
            "ada_faktor_kritis": ada_kritis,
            "alasan_kritis": alasan_kritis,
            "keputusan_per_agent": keputusan_map,
        }

    def _kumpulkan_rekomendasi(self, hasil: Dict) -> List[str]:
        """Kumpulkan dan prioritaskan semua rekomendasi."""
        semua = []
        for agent_nama, agent_hasil in hasil.items():
            for rek in agent_hasil.get("rekomendasi", []):
                semua.append(f"[{agent_nama.upper()}] {rek}")
        return semua

    def _kumpulkan_alert(self, hasil: Dict) -> List[str]:
        """Kumpulkan semua alert dari agent."""
        semua = []
        for agent_nama, agent_hasil in hasil.items():
            for alert in agent_hasil.get("alerts", []):
                semua.append(f"[{agent_nama.upper()}] {alert}")
        return semua

    def _analisis_relevansi_insiden(self, hasil: Dict) -> Dict:
        """
        Analisis seberapa mirip kondisi saat ini dengan insiden KM Putri Sakinah.
        """
        insiden = INSIDEN_KM_PUTRI_SAKINAH
        faktor_mirip = []
        faktor_dicegah = []
        skor_kemiripan = 0

        # Cek cuaca buruk
        cuaca_skor = hasil.get("cuaca", {}).get("hasil", {}).get("skor_risiko", 0)
        if cuaca_skor > 40:
            faktor_mirip.append("Kondisi cuaca buruk (serupa insiden)")
            skor_kemiripan += 25
        else:
            faktor_dicegah.append("Cuaca dipantau dan dikendalikan")

        # Cek rute Selat Padar
        rute_data = hasil.get("rute", {}).get("hasil", {}).get("detail_analisis", {})
        if rute_data.get("melewati_selat_padar"):
            skor_kemiripan += 15
            faktor_mirip.append("Rute melewati Selat Padar (lokasi insiden)")
        else:
            faktor_dicegah.append("Rute dialihkan dari Selat Padar")

        # Cek penumpang asing
        pax_data = hasil.get("penumpang", {}).get("hasil", {}).get("detail_analisis", {})
        if pax_data.get("penumpang_asing", 0) > 0:
            skor_kemiripan += 10
            faktor_mirip.append("Ada penumpang WNA (serupa insiden: 4 WN Spanyol)")

        # Cek keselamatan
        kapal_skor = hasil.get("kapal", {}).get("hasil", {}).get("skor_risiko", 0)
        if kapal_skor > 40:
            skor_kemiripan += 20
            faktor_mirip.append("Kondisi kapal berisiko")
        else:
            faktor_dicegah.append("Kapal telah diperiksa dan memenuhi standar")

        darurat_skor = hasil.get("darurat", {}).get("hasil", {}).get("skor_risiko", 0)
        if darurat_skor > 40:
            skor_kemiripan += 15
            faktor_mirip.append("Kesiapan darurat kurang")
        else:
            faktor_dicegah.append("Sistem darurat terverifikasi")

        return {
            "insiden_referensi": f"{insiden.nama_kapal} - {insiden.tanggal}",
            "lokasi_insiden": insiden.lokasi,
            "korban_insiden": f"{insiden.korban_jiwa} jiwa (WN Spanyol)",
            "skor_kemiripan": min(100, skor_kemiripan),
            "faktor_serupa": faktor_mirip,
            "faktor_tercegah": faktor_dicegah,
            "pencegahan_aktif": len(faktor_dicegah),
            "total_rekomendasi_insiden": len(insiden.rekomendasi_pencegahan),
        }
