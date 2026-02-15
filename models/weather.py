"""
Model data untuk kondisi cuaca dan laut.
"""

from dataclasses import dataclass
from config import WeatherCondition, SeaState


@dataclass
class WeatherData:
    """Model data kondisi cuaca dan laut."""
    # Cuaca
    kondisi: WeatherCondition = WeatherCondition.CERAH
    suhu_celsius: float = 30.0
    kelembapan_persen: float = 70.0
    kecepatan_angin_knot: float = 5.0
    arah_angin_degree: float = 180.0
    jarak_pandang_nm: float = 10.0     # Nautical miles
    curah_hujan_mm: float = 0.0
    probabilitas_hujan_persen: float = 10.0

    # Laut
    kondisi_laut: SeaState = SeaState.TENANG
    tinggi_gelombang_m: float = 0.3
    periode_gelombang_detik: float = 5.0
    arah_gelombang_degree: float = 180.0
    kecepatan_arus_knot: float = 0.5
    arah_arus_degree: float = 90.0
    suhu_air_celsius: float = 28.0
    pasang_surut_status: str = "pasang"  # "pasang" atau "surut"
    pasang_surut_meter: float = 1.5

    def skor_keamanan_cuaca(self) -> float:
        """Skor keamanan cuaca (0-100, semakin tinggi semakin aman)."""
        skor = 100.0

        # Angin - kurangi skor berdasarkan kecepatan
        if self.kecepatan_angin_knot > 30:
            skor -= 40
        elif self.kecepatan_angin_knot > 25:
            skor -= 30
        elif self.kecepatan_angin_knot > 20:
            skor -= 20
        elif self.kecepatan_angin_knot > 15:
            skor -= 10

        # Gelombang
        if self.tinggi_gelombang_m > 4.0:
            skor -= 40
        elif self.tinggi_gelombang_m > 2.5:
            skor -= 30
        elif self.tinggi_gelombang_m > 1.5:
            skor -= 15
        elif self.tinggi_gelombang_m > 1.0:
            skor -= 5

        # Jarak pandang
        if self.jarak_pandang_nm < 0.5:
            skor -= 30
        elif self.jarak_pandang_nm < 1.0:
            skor -= 20
        elif self.jarak_pandang_nm < 3.0:
            skor -= 10

        # Arus
        if self.kecepatan_arus_knot > 4.0:
            skor -= 20
        elif self.kecepatan_arus_knot > 3.0:
            skor -= 10
        elif self.kecepatan_arus_knot > 2.0:
            skor -= 5

        return max(0.0, min(100.0, skor))

    def deskripsi_kondisi(self) -> str:
        """Deskripsi kondisi cuaca dalam bahasa Indonesia."""
        parts = []
        parts.append(f"Cuaca: {self.kondisi.value}")
        parts.append(f"Angin: {self.kecepatan_angin_knot} knot dari {self.arah_angin_degree}°")
        parts.append(f"Gelombang: {self.tinggi_gelombang_m}m ({self.kondisi_laut.name})")
        parts.append(f"Jarak pandang: {self.jarak_pandang_nm} NM")
        parts.append(f"Arus: {self.kecepatan_arus_knot} knot")
        return " | ".join(parts)
