"""
Model data untuk kapal/vessel.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class PeralatanKeselamatan:
    """Data peralatan keselamatan kapal."""
    jumlah_life_jacket: int = 0
    jumlah_life_raft: int = 0
    jumlah_fire_extinguisher: int = 0
    ada_epirb: bool = False             # Emergency Position Indicating Radio Beacon
    ada_radio_komunikasi: bool = False
    ada_gps: bool = False
    ada_radar: bool = False
    ada_first_aid_kit: bool = False
    ada_flare: bool = False
    kondisi_persen: float = 100.0       # Kondisi peralatan (0-100%)

    def skor_kelengkapan(self) -> float:
        """Hitung skor kelengkapan peralatan (0-100)."""
        items = [
            self.ada_epirb, self.ada_radio_komunikasi,
            self.ada_gps, self.ada_radar,
            self.ada_first_aid_kit, self.ada_flare,
        ]
        skor_ada = (sum(items) / len(items)) * 60
        skor_kondisi = (self.kondisi_persen / 100) * 40
        return round(skor_ada + skor_kondisi, 1)


@dataclass
class Crew:
    """Data kru kapal."""
    nama: str = ""
    jabatan: str = ""
    sertifikasi: List[str] = field(default_factory=list)
    pengalaman_tahun: int = 0
    pelatihan_keselamatan: bool = False
    pelatihan_p3k: bool = False
    familiar_area_lokal: bool = False


@dataclass
class Vessel:
    """Model data utama untuk kapal wisata."""
    nama: str = ""
    tipe: str = "Kapal Wisata"
    nomor_registrasi: str = ""
    tahun_pembuatan: int = 2000
    panjang_meter: float = 0.0
    kapasitas_penumpang: int = 0
    jumlah_penumpang_saat_ini: int = 0
    jumlah_crew: int = 0
    crew_list: List[Crew] = field(default_factory=list)
    peralatan: PeralatanKeselamatan = field(default_factory=PeralatanKeselamatan)

    # Kondisi kapal
    kondisi_mesin_persen: float = 100.0
    kondisi_lambung_persen: float = 100.0
    terakhir_maintenance: Optional[str] = None
    terakhir_inspeksi: Optional[str] = None
    sertifikat_laik_laut: bool = False
    tanggal_sertifikat_exp: Optional[str] = None

    # Posisi
    latitude: float = 0.0
    longitude: float = 0.0
    kecepatan_knot: float = 0.0
    heading_degree: float = 0.0

    def usia_kapal(self) -> int:
        return datetime.now().year - self.tahun_pembuatan

    def rasio_penumpang(self) -> float:
        if self.kapasitas_penumpang == 0:
            return 0.0
        return (self.jumlah_penumpang_saat_ini / self.kapasitas_penumpang) * 100

    def rasio_life_jacket(self) -> float:
        total_orang = self.jumlah_penumpang_saat_ini + self.jumlah_crew
        if total_orang == 0:
            return 0.0
        return self.peralatan.jumlah_life_jacket / total_orang

    def skor_kondisi_kapal(self) -> float:
        """Skor kondisi kapal secara keseluruhan (0-100)."""
        skor = 0.0
        skor += (self.kondisi_mesin_persen / 100) * 30
        skor += (self.kondisi_lambung_persen / 100) * 20
        skor += (1.0 if self.sertifikat_laik_laut else 0.0) * 20
        skor += self.peralatan.skor_kelengkapan() / 100 * 30
        return round(skor * 100 / 100, 1)

    def crew_terlatih_persen(self) -> float:
        if not self.crew_list:
            return 0.0
        terlatih = sum(1 for c in self.crew_list if c.pelatihan_keselamatan)
        return (terlatih / len(self.crew_list)) * 100
