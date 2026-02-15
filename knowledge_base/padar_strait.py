"""
Knowledge Base: Data Spesifik Perairan Selat Padar
===================================================
Informasi geografis dan kondisi perairan Selat Padar, Labuan Bajo.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class TitikBahaya:
    """Titik berbahaya di perairan."""
    nama: str = ""
    latitude: float = 0.0
    longitude: float = 0.0
    jenis: str = ""    # "karang", "arus_kuat", "perairan_dangkal"
    deskripsi: str = ""
    radius_bahaya_nm: float = 0.5


@dataclass
class RuteWisata:
    """Rute wisata di perairan Labuan Bajo."""
    nama: str = ""
    titik_awal: str = ""
    titik_akhir: str = ""
    jarak_nm: float = 0.0
    waktu_tempuh_jam: float = 0.0
    level_kesulitan: str = "sedang"  # rendah, sedang, tinggi
    melewati_selat_padar: bool = False
    catatan_khusus: List[str] = field(default_factory=list)


# ============================================================
# DATA GEOGRAFIS SELAT PADAR
# ============================================================

INFO_SELAT_PADAR: Dict = {
    "nama": "Selat Padar (Padar Strait)",
    "lokasi": "Antara Pulau Padar dan Pulau Rinca, Taman Nasional Komodo",
    "koordinat_tengah": {"lat": -8.65, "lon": 119.60},
    "lebar_minimum_nm": 0.8,
    "lebar_maximum_nm": 2.5,
    "panjang_nm": 4.0,
    "kedalaman_rata2_m": 80,
    "kedalaman_max_m": 200,
    "karakteristik": [
        "Arus pasang surut yang sangat kuat (hingga 4-6 knot)",
        "Penyempitan selat menciptakan efek venturi pada arus",
        "Perubahan arus yang cepat saat pergantian pasang-surut",
        "Area karang tersebar di sisi barat dan timur selat",
        "Gelombang pecah di beberapa titik saat arus melawan angin",
        "Pusaran air (whirlpool) dapat terbentuk saat arus kuat",
    ],
    "musim_berbahaya": {
        "Desember-Februari": "Musim hujan, angin barat, gelombang tinggi",
        "Juli-Agustus": "Angin tenggara kuat, tapi umumnya lebih aman",
    },
    "waktu_berbahaya": [
        "Saat pergantian pasang ke surut (arus paling kuat)",
        "Saat angin berlawanan arah dengan arus",
        "Pagi sangat dini (kurang cahaya) dan malam hari",
    ],
}


# ============================================================
# TITIK-TITIK BAHAYA
# ============================================================

TITIK_BAHAYA_SELAT_PADAR: List[TitikBahaya] = [
    TitikBahaya(
        nama="Karang Barat Padar",
        latitude=-8.64, longitude=119.57,
        jenis="karang",
        deskripsi="Formasi karang dangkal di sisi barat Pulau Padar",
        radius_bahaya_nm=0.3,
    ),
    TitikBahaya(
        nama="Zona Arus Kuat Tengah",
        latitude=-8.65, longitude=119.60,
        jenis="arus_kuat",
        deskripsi="Area penyempitan selat dengan arus hingga 6 knot",
        radius_bahaya_nm=0.5,
    ),
    TitikBahaya(
        nama="Perairan Dangkal Timur",
        latitude=-8.66, longitude=119.63,
        jenis="perairan_dangkal",
        deskripsi="Area dangkal di sisi timur dengan kedalaman < 5 meter",
        radius_bahaya_nm=0.2,
    ),
    TitikBahaya(
        nama="Batu Karang Selatan",
        latitude=-8.68, longitude=119.59,
        jenis="karang",
        deskripsi="Karang tersembunyi dekat permukaan saat surut",
        radius_bahaya_nm=0.2,
    ),
    TitikBahaya(
        nama="Zona Pusaran Air",
        latitude=-8.65, longitude=119.61,
        jenis="arus_kuat",
        deskripsi="Area terbentuknya pusaran air saat arus kuat",
        radius_bahaya_nm=0.3,
    ),
]


# ============================================================
# RUTE WISATA POPULER
# ============================================================

RUTE_WISATA_LABUAN_BAJO: List[RuteWisata] = [
    RuteWisata(
        nama="Labuan Bajo - Pulau Padar",
        titik_awal="Pelabuhan Labuan Bajo",
        titik_akhir="Dermaga Pulau Padar",
        jarak_nm=22.0, waktu_tempuh_jam=2.5,
        level_kesulitan="sedang",
        melewati_selat_padar=True,
        catatan_khusus=[
            "Melewati Selat Padar - perhatikan arus",
            "Waktu terbaik: pagi hari saat arus tenang",
            "Hindari saat cuaca buruk atau gelombang tinggi",
        ],
    ),
    RuteWisata(
        nama="Labuan Bajo - Pulau Rinca",
        titik_awal="Pelabuhan Labuan Bajo",
        titik_akhir="Dermaga Loh Buaya, Rinca",
        jarak_nm=18.0, waktu_tempuh_jam=2.0,
        level_kesulitan="rendah",
        melewati_selat_padar=False,
        catatan_khusus=["Rute relatif terlindung", "Alternatif lebih aman dari rute Padar"],
    ),
    RuteWisata(
        nama="Labuan Bajo - Pulau Komodo",
        titik_awal="Pelabuhan Labuan Bajo",
        titik_akhir="Dermaga Loh Liang, Komodo",
        jarak_nm=35.0, waktu_tempuh_jam=3.5,
        level_kesulitan="tinggi",
        melewati_selat_padar=True,
        catatan_khusus=[
            "Rute panjang melewati perairan terbuka",
            "Melewati Selat Padar dan Selat Lintah",
            "Hanya untuk kapal berukuran memadai",
        ],
    ),
]


# ============================================================
# KONDISI CUACA RATA-RATA PER BULAN
# ============================================================

CUACA_BULANAN_LABUAN_BAJO: Dict[str, Dict] = {
    "Januari": {
        "angin_rata2_knot": 12, "gelombang_rata2_m": 1.5,
        "curah_hujan_mm": 180, "risiko": "TINGGI",
        "catatan": "Puncak musim hujan, angin barat kuat",
    },
    "Februari": {
        "angin_rata2_knot": 11, "gelombang_rata2_m": 1.3,
        "curah_hujan_mm": 160, "risiko": "TINGGI",
        "catatan": "Masih musim hujan, gelombang tinggi",
    },
    "Maret": {
        "angin_rata2_knot": 8, "gelombang_rata2_m": 1.0,
        "curah_hujan_mm": 120, "risiko": "SEDANG",
        "catatan": "Transisi, cuaca mulai membaik",
    },
    "April": {
        "angin_rata2_knot": 6, "gelombang_rata2_m": 0.7,
        "curah_hujan_mm": 70, "risiko": "RENDAH",
        "catatan": "Awal musim kemarau, cukup aman",
    },
    "Mei": {
        "angin_rata2_knot": 8, "gelombang_rata2_m": 0.8,
        "curah_hujan_mm": 40, "risiko": "RENDAH",
        "catatan": "Musim kemarau, angin tenggara mulai",
    },
    "Juni": {
        "angin_rata2_knot": 10, "gelombang_rata2_m": 0.9,
        "curah_hujan_mm": 20, "risiko": "RENDAH",
        "catatan": "Musim kemarau, baik untuk berlayar",
    },
    "Juli": {
        "angin_rata2_knot": 12, "gelombang_rata2_m": 1.0,
        "curah_hujan_mm": 10, "risiko": "SEDANG",
        "catatan": "Angin tenggara kencang tapi stabil",
    },
    "Agustus": {
        "angin_rata2_knot": 14, "gelombang_rata2_m": 1.2,
        "curah_hujan_mm": 5, "risiko": "SEDANG",
        "catatan": "Angin paling kencang, tapi prediktabel",
    },
    "September": {
        "angin_rata2_knot": 10, "gelombang_rata2_m": 0.9,
        "curah_hujan_mm": 15, "risiko": "RENDAH",
        "catatan": "Akhir musim kemarau, kondisi baik",
    },
    "Oktober": {
        "angin_rata2_knot": 8, "gelombang_rata2_m": 0.7,
        "curah_hujan_mm": 40, "risiko": "RENDAH",
        "catatan": "Transisi ke musim hujan",
    },
    "November": {
        "angin_rata2_knot": 8, "gelombang_rata2_m": 1.0,
        "curah_hujan_mm": 100, "risiko": "SEDANG",
        "catatan": "Awal musim hujan, mulai ada hujan",
    },
    "Desember": {
        "angin_rata2_knot": 12, "gelombang_rata2_m": 1.5,
        "curah_hujan_mm": 170, "risiko": "TINGGI",
        "catatan": "Musim hujan, gelombang tinggi - BULAN INSIDEN KM PUTRI SAKINAH",
    },
}


def get_risiko_area(bulan: str) -> Dict:
    """Dapatkan informasi risiko untuk bulan tertentu."""
    data = CUACA_BULANAN_LABUAN_BAJO.get(bulan, {})
    if not data:
        return {"error": f"Data tidak tersedia untuk bulan {bulan}"}

    return {
        "bulan": bulan,
        "risiko": data["risiko"],
        "detail": data,
        "area_bahaya": [t.nama for t in TITIK_BAHAYA_SELAT_PADAR],
        "rekomendasi": _rekomendasi_per_risiko(data["risiko"]),
    }


def _rekomendasi_per_risiko(risiko: str) -> List[str]:
    """Rekomendasi berdasarkan level risiko."""
    if risiko == "RENDAH":
        return [
            "Pelayaran dapat dilakukan dengan pemantauan standar",
            "Tetap lakukan safety briefing sebelum keberangkatan",
        ]
    elif risiko == "SEDANG":
        return [
            "Pelayaran dilakukan dengan kewaspadaan tinggi",
            "Periksa prakiraan cuaca detail sebelum berangkat",
            "Hindari Selat Padar saat arus puncak",
            "Pastikan semua peralatan keselamatan berfungsi",
        ]
    elif risiko == "TINGGI":
        return [
            "Pertimbangkan menunda pelayaran",
            "Jika tetap berlayar, gunakan rute alternatif (hindari Selat Padar)",
            "Wajib life jacket sepanjang pelayaran",
            "Siapkan rencana darurat dan evakuasi",
            "Tingkatkan frekuensi komunikasi dengan stasiun pantai",
        ]
    else:
        return [
            "JANGAN BERLAYAR - risiko terlalu tinggi",
            "Tunggu kondisi cuaca membaik",
        ]
