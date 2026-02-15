"""
Simulation Scenarios
====================
Skenario simulasi untuk demonstrasi sistem MSIAS,
termasuk rekonstruksi kondisi insiden KM Putri Sakinah.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Dict


def skenario_km_putri_sakinah() -> Dict:
    """
    Skenario 1: Rekonstruksi kondisi insiden KM Putri Sakinah.
    Kapal wisata berlayar di Selat Padar saat cuaca buruk (26 Des 2025).
    
    Skenario ini merekonstruksi kondisi yang mungkin terjadi saat insiden,
    termasuk cuaca buruk, arus kuat, dan kurangnya persiapan keselamatan.
    Agent system seharusnya MENCEGAH pelayaran ini.
    """
    return {
        "nama_skenario": "Rekonstruksi Insiden KM Putri Sakinah (26 Desember 2025)",
        "deskripsi": (
            "Simulasi kondisi saat kecelakaan KM Putri Sakinah di Selat Padar.\n"
            "Kapal wisata membawa penumpang termasuk 4 WN Spanyol berlayar\n"
            "di Selat Padar saat musim hujan dengan gelombang tinggi dan arus kuat.\n"
            "TUJUAN: Sistem agent harus MENDETEKSI dan MENCEGAH pelayaran ini."
        ),
        "cuaca": {
            "kondisi": "HUJAN_LEBAT",
            "kecepatan_angin_knot": 28,
            "tinggi_gelombang_m": 3.0,
            "jarak_pandang_nm": 1.5,
            "kecepatan_arus_knot": 4.5,
            "curah_hujan_mm": 35,
            "suhu_air_celsius": 27,
            "kondisi_laut": "BERGELOMBANG_KASAR",
            "bulan": "Desember",
            "pasang_surut_status": "surut",
            "arah_angin_degree": 270,
            "arah_arus_degree": 180,
        },
        "kapal": {
            "nama": "KM Putri Sakinah",
            "tipe": "Kapal Wisata",
            "usia_kapal": 15,
            "kapasitas_penumpang": 30,
            "jumlah_penumpang": 28,
            "jumlah_crew": 5,
            "kondisi_mesin_persen": 65,
            "kondisi_lambung_persen": 60,
            "sertifikat_laik_laut": True,
            "nakhoda_bersertifikat": True,
            "crew_terlatih_persen": 40,
            "peralatan": {
                "jumlah_life_jacket": 25,
                "jumlah_life_raft": 1,
                "jumlah_fire_extinguisher": 2,
                "ada_epirb": False,
                "ada_radio_komunikasi": True,
                "ada_gps": True,
                "ada_radar": False,
                "ada_first_aid_kit": True,
                "ada_flare": False,
                "kondisi_persen": 55,
            },
        },
        "rute": {
            "tujuan": "Pulau Padar",
            "melewati_selat_padar": True,
            "waktu_keberangkatan": "07:30",
            "latitude": -8.65,
            "longitude": 119.60,
        },
        "penumpang": {
            "jumlah_total": 28,
            "jumlah_asing": 6,
            "jumlah_anak": 2,
            "jumlah_lansia": 1,
            "safety_briefing_done": False,
            "briefing_multibahasa": False,
            "semua_pakai_life_jacket": False,
            "manifest_tercatat": False,
            "info_darurat_diberikan": False,
            "nationalitas_asing": ["Spanyol", "Prancis", "Jerman"],
        },
        "darurat": {
            "radio_teruji": False,
            "ada_handphone_darurat": True,
            "crew_latihan_darurat": False,
            "prosedur_darurat_tersedia": False,
            "drill_terakhir": "tidak pernah",
            "jarak_ke_pelabuhan_nm": 12,
            "jarak_ke_shelter_nm": 2,
            "coverage_sinyal": True,
        },
    }


def skenario_kondisi_aman() -> Dict:
    """
    Skenario 2: Kondisi ideal/aman untuk berlayar.
    Semua parameter dalam batas aman, kapal laik, cuaca baik.
    Agent system seharusnya MENGIZINKAN pelayaran ini.
    """
    return {
        "nama_skenario": "Pelayaran Aman - Kondisi Ideal",
        "deskripsi": (
            "Simulasi kondisi ideal untuk pelayaran wisata di Labuan Bajo.\n"
            "Cuaca cerah, kapal dalam kondisi prima, semua prosedur terpenuhi.\n"
            "TUJUAN: Sistem agent harus MENGIZINKAN pelayaran ini."
        ),
        "cuaca": {
            "kondisi": "CERAH",
            "kecepatan_angin_knot": 8,
            "tinggi_gelombang_m": 0.5,
            "jarak_pandang_nm": 10,
            "kecepatan_arus_knot": 1.5,
            "curah_hujan_mm": 0,
            "suhu_air_celsius": 29,
            "kondisi_laut": "BERGELOMBANG_HALUS",
            "bulan": "September",
            "pasang_surut_status": "pasang",
            "arah_angin_degree": 135,
            "arah_arus_degree": 90,
        },
        "kapal": {
            "nama": "KM Bahari Sejahtera",
            "tipe": "Kapal Wisata",
            "usia_kapal": 5,
            "kapasitas_penumpang": 40,
            "jumlah_penumpang": 25,
            "jumlah_crew": 6,
            "kondisi_mesin_persen": 95,
            "kondisi_lambung_persen": 92,
            "sertifikat_laik_laut": True,
            "nakhoda_bersertifikat": True,
            "crew_terlatih_persen": 100,
            "peralatan": {
                "jumlah_life_jacket": 50,
                "jumlah_life_raft": 3,
                "jumlah_fire_extinguisher": 4,
                "ada_epirb": True,
                "ada_radio_komunikasi": True,
                "ada_gps": True,
                "ada_radar": True,
                "ada_first_aid_kit": True,
                "ada_flare": True,
                "kondisi_persen": 95,
            },
        },
        "rute": {
            "tujuan": "Pulau Rinca",
            "melewati_selat_padar": False,
            "waktu_keberangkatan": "08:00",
            "latitude": -8.50,
            "longitude": 119.70,
        },
        "penumpang": {
            "jumlah_total": 25,
            "jumlah_asing": 10,
            "jumlah_anak": 3,
            "jumlah_lansia": 2,
            "safety_briefing_done": True,
            "briefing_multibahasa": True,
            "semua_pakai_life_jacket": True,
            "manifest_tercatat": True,
            "info_darurat_diberikan": True,
            "nationalitas_asing": ["Australia", "Jepang", "Belanda"],
        },
        "darurat": {
            "radio_teruji": True,
            "ada_handphone_darurat": True,
            "crew_latihan_darurat": True,
            "prosedur_darurat_tersedia": True,
            "drill_terakhir": "1 bulan lalu",
            "jarak_ke_pelabuhan_nm": 8,
            "jarak_ke_shelter_nm": 3,
            "coverage_sinyal": True,
        },
    }


def skenario_risiko_sedang() -> Dict:
    """
    Skenario 3: Kondisi menengah - ada beberapa faktor risiko.
    Agent system seharusnya MENGIZINKAN DENGAN SYARAT.
    """
    return {
        "nama_skenario": "Pelayaran Risiko Sedang - Perlu Perhatian",
        "deskripsi": (
            "Simulasi kondisi dengan beberapa faktor risiko sedang.\n"
            "Cuaca mendung dengan angin agak kencang, kapal cukup baik\n"
            "tapi ada beberapa kekurangan peralatan.\n"
            "TUJUAN: Sistem agent harus MENGIZINKAN DENGAN SYARAT."
        ),
        "cuaca": {
            "kondisi": "BERAWAN",
            "kecepatan_angin_knot": 18,
            "tinggi_gelombang_m": 1.5,
            "jarak_pandang_nm": 4,
            "kecepatan_arus_knot": 2.5,
            "curah_hujan_mm": 5,
            "suhu_air_celsius": 28,
            "kondisi_laut": "BERGELOMBANG_RINGAN",
            "bulan": "November",
            "pasang_surut_status": "pasang",
            "arah_angin_degree": 225,
            "arah_arus_degree": 150,
        },
        "kapal": {
            "nama": "KM Flores Indah",
            "tipe": "Kapal Wisata",
            "usia_kapal": 10,
            "kapasitas_penumpang": 35,
            "jumlah_penumpang": 30,
            "jumlah_crew": 5,
            "kondisi_mesin_persen": 80,
            "kondisi_lambung_persen": 78,
            "sertifikat_laik_laut": True,
            "nakhoda_bersertifikat": True,
            "crew_terlatih_persen": 60,
            "peralatan": {
                "jumlah_life_jacket": 38,
                "jumlah_life_raft": 2,
                "jumlah_fire_extinguisher": 3,
                "ada_epirb": False,
                "ada_radio_komunikasi": True,
                "ada_gps": True,
                "ada_radar": False,
                "ada_first_aid_kit": True,
                "ada_flare": True,
                "kondisi_persen": 75,
            },
        },
        "rute": {
            "tujuan": "Pulau Padar",
            "melewati_selat_padar": True,
            "waktu_keberangkatan": "09:00",
            "latitude": -8.55,
            "longitude": 119.65,
        },
        "penumpang": {
            "jumlah_total": 30,
            "jumlah_asing": 8,
            "jumlah_anak": 0,
            "jumlah_lansia": 0,
            "safety_briefing_done": True,
            "briefing_multibahasa": True,
            "semua_pakai_life_jacket": True,
            "manifest_tercatat": True,
            "info_darurat_diberikan": True,
            "nationalitas_asing": ["Korea Selatan", "Inggris"],
        },
        "darurat": {
            "radio_teruji": True,
            "ada_handphone_darurat": True,
            "crew_latihan_darurat": True,
            "prosedur_darurat_tersedia": True,
            "drill_terakhir": "3 bulan lalu",
            "jarak_ke_pelabuhan_nm": 10,
            "jarak_ke_shelter_nm": 4,
            "coverage_sinyal": True,
        },
    }


def skenario_cuaca_realtime() -> Dict:
    """
    Skenario 4: Analisis cuaca real-time dari Open-Meteo API.
    Mengambil data cuaca LIVE untuk area Selat Padar / Labuan Bajo
    dan menjalankan analisis keselamatan menggunakan multi-agent system.
    
    Returns:
        Dict skenario dengan data cuaca live, atau None jika gagal.
    """
    from utils.weather_api import ambil_cuaca_realtime, konversi_ke_skenario

    data_api = ambil_cuaca_realtime()
    if data_api is None:
        return None

    return konversi_ke_skenario(data_api)


SEMUA_SKENARIO = {
    "1": skenario_km_putri_sakinah,
    "2": skenario_kondisi_aman,
    "3": skenario_risiko_sedang,
    "4": skenario_cuaca_realtime,
}
