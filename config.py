"""
Konfigurasi Sistem Intelligent Agent Keselamatan Maritim
========================================================
Sistem ini dirancang untuk mencegah kecelakaan laut serupa dengan
insiden KM Putri Sakinah di perairan Selat Padar, NTT (26 Desember 2025).
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class RiskLevel(Enum):
    """Level risiko keselamatan maritim."""
    RENDAH = "RENDAH"
    SEDANG = "SEDANG"
    TINGGI = "TINGGI"
    KRITIS = "KRITIS"


class AgentStatus(Enum):
    """Status operasional agent."""
    AKTIF = "AKTIF"
    NONAKTIF = "NONAKTIF"
    MONITORING = "MONITORING"
    ALERT = "ALERT"


class WeatherCondition(Enum):
    """Kondisi cuaca laut."""
    CERAH = "CERAH"
    BERAWAN = "BERAWAN"
    HUJAN_RINGAN = "HUJAN_RINGAN"
    HUJAN_LEBAT = "HUJAN_LEBAT"
    BADAI = "BADAI"
    KABUT = "KABUT"


class SeaState(Enum):
    """Skala kondisi laut (Douglas Sea Scale)."""
    TENANG = 0          # 0 m
    BERIAK = 1          # 0-0.1 m
    BERGELOMBANG_HALUS = 2   # 0.1-0.5 m
    BERGELOMBANG_RINGAN = 3  # 0.5-1.25 m
    BERGELOMBANG_SEDANG = 4  # 1.25-2.5 m
    BERGELOMBANG_KASAR = 5   # 2.5-4 m
    BERGELOMBANG_TINGGI = 6  # 4-6 m
    BERGELOMBANG_SANGAT_TINGGI = 7  # 6-9 m
    BERGELOMBANG_EKSTREM = 8  # 9-14 m


@dataclass
class SystemConfig:
    """Konfigurasi utama sistem."""
    nama_sistem: str = "Maritime Safety Intelligent Agent System (MSIAS)"
    versi: str = "1.0.0"
    lokasi_fokus: str = "Selat Padar, Labuan Bajo, NTT"

    # Threshold keselamatan
    max_kecepatan_angin_knot: float = 25.0        # Knot
    max_tinggi_gelombang_m: float = 2.5            # Meter
    min_jarak_pandang_nm: float = 1.0              # Nautical miles
    max_kapasitas_penumpang_pct: float = 100.0     # Persentase
    min_rasio_life_jacket: float = 1.2             # 120% penumpang
    max_usia_kapal_tahun: int = 25                 # Tahun
    min_crew_terlatih_pct: float = 80.0            # Persentase

    # Interval monitoring (detik)
    weather_check_interval: int = 300    # 5 menit
    vessel_check_interval: int = 600     # 10 menit
    route_check_interval: int = 120      # 2 menit

    # Bobot risiko untuk setiap faktor
    bobot_risiko: Dict[str, float] = field(default_factory=lambda: {
        "cuaca": 0.25,
        "kondisi_kapal": 0.25,
        "rute": 0.20,
        "penumpang": 0.15,
        "kesiapan_darurat": 0.15,
    })


@dataclass
class AreaConfig:
    """Konfigurasi area Selat Padar."""
    nama: str = "Selat Padar"
    latitude_min: float = -8.70
    latitude_max: float = -8.60
    longitude_min: float = 119.55
    longitude_max: float = 119.65
    kedalaman_min_m: float = 15.0
    kedalaman_max_m: float = 200.0
    arus_max_knot: float = 4.0
    zona_bahaya: List[str] = field(default_factory=lambda: [
        "Karang Selat Padar Barat",
        "Zona Arus Kuat Tengah Selat",
        "Perairan Dangkal Sisi Timur",
    ])
    pelabuhan_terdekat: List[str] = field(default_factory=lambda: [
        "Pelabuhan Labuan Bajo (12 NM)",
        "Dermaga Pulau Padar (2 NM)",
        "Dermaga Pulau Rinca (8 NM)",
    ])


# Instance konfigurasi global
SYSTEM_CONFIG = SystemConfig()
AREA_CONFIG = AreaConfig()
