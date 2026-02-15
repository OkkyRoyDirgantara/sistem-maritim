"""
Model data untuk penilaian risiko.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional

from config import RiskLevel


@dataclass
class RiskFactor:
    """Faktor risiko individual."""
    nama: str = ""
    kategori: str = ""
    skor: float = 0.0          # 0-100 (0=aman, 100=berbahaya)
    bobot: float = 0.0         # Bobot faktor
    deskripsi: str = ""
    rekomendasi: str = ""


@dataclass
class RiskAssessment:
    """Penilaian risiko keseluruhan."""
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    skor_total: float = 0.0    # 0-100
    level: RiskLevel = RiskLevel.RENDAH
    faktor_risiko: List[RiskFactor] = field(default_factory=list)
    rekomendasi_utama: List[str] = field(default_factory=list)
    keputusan: str = ""         # "LAYAR", "TUNDA", "BATALKAN"
    alasan_keputusan: str = ""

    def hitung_skor_total(self) -> float:
        """Hitung skor risiko total berdasarkan semua faktor."""
        if not self.faktor_risiko:
            return 0.0

        total_bobot = sum(f.bobot for f in self.faktor_risiko)
        if total_bobot == 0:
            return 0.0

        skor = sum(f.skor * f.bobot for f in self.faktor_risiko) / total_bobot
        self.skor_total = round(skor, 1)
        self._tentukan_level()
        self._tentukan_keputusan()
        return self.skor_total

    def _tentukan_level(self):
        """Tentukan level risiko berdasarkan skor."""
        if self.skor_total <= 25:
            self.level = RiskLevel.RENDAH
        elif self.skor_total <= 50:
            self.level = RiskLevel.SEDANG
        elif self.skor_total <= 75:
            self.level = RiskLevel.TINGGI
        else:
            self.level = RiskLevel.KRITIS

    def _tentukan_keputusan(self):
        """Tentukan keputusan pelayaran berdasarkan level risiko."""
        if self.level == RiskLevel.RENDAH:
            self.keputusan = "LAYAR"
            self.alasan_keputusan = "Kondisi aman untuk berlayar dengan pemantauan standar."
        elif self.level == RiskLevel.SEDANG:
            self.keputusan = "LAYAR_DENGAN_PERHATIAN"
            self.alasan_keputusan = "Berlayar diizinkan dengan peningkatan kewaspadaan dan pemantauan ketat."
        elif self.level == RiskLevel.TINGGI:
            self.keputusan = "TUNDA"
            self.alasan_keputusan = "Pelayaran harus DITUNDA hingga kondisi membaik."
        else:
            self.keputusan = "BATALKAN"
            self.alasan_keputusan = "Pelayaran harus DIBATALKAN. Risiko terlalu tinggi."

    def tambah_faktor(self, nama: str, kategori: str, skor: float,
                      bobot: float, deskripsi: str, rekomendasi: str):
        """Tambahkan faktor risiko baru."""
        self.faktor_risiko.append(RiskFactor(
            nama=nama, kategori=kategori, skor=skor,
            bobot=bobot, deskripsi=deskripsi, rekomendasi=rekomendasi
        ))

    def get_faktor_tertinggi(self, n: int = 3) -> List[RiskFactor]:
        """Dapatkan n faktor risiko tertinggi."""
        return sorted(self.faktor_risiko, key=lambda f: f.skor, reverse=True)[:n]


@dataclass
class EmergencyPlan:
    """Rencana tanggap darurat."""
    jenis_darurat: str = ""
    langkah_langkah: List[str] = field(default_factory=list)
    kontak_darurat: Dict[str, str] = field(default_factory=lambda: {
        "SAR Labuan Bajo": "+62 385 41234",
        "BASARNAS NTT": "+62 380 833111",
        "Polisi Air": "110",
        "Syahbandar Labuan Bajo": "+62 385 41567",
        "Rumah Sakit Labuan Bajo": "+62 385 41890",
    })
    titik_evakuasi: List[str] = field(default_factory=list)
    waktu_respons_estimasi_menit: int = 30
