"""
Knowledge Base: Data Insiden KM Putri Sakinah & Historis
========================================================
Data kecelakaan maritim untuk pembelajaran agent.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class InsidenMaritim:
    """Data insiden kecelakaan maritim."""
    id: str = ""
    nama_kapal: str = ""
    tanggal: str = ""
    lokasi: str = ""
    jenis_insiden: str = ""
    korban_jiwa: int = 0
    korban_luka: int = 0
    jumlah_penumpang: int = 0
    penyebab: List[str] = field(default_factory=list)
    faktor_kontribusi: List[str] = field(default_factory=list)
    pelajaran: List[str] = field(default_factory=list)
    rekomendasi_pencegahan: List[str] = field(default_factory=list)


# ============================================================
# INSIDEN UTAMA: KM PUTRI SAKINAH
# ============================================================

INSIDEN_KM_PUTRI_SAKINAH = InsidenMaritim(
    id="INC-2025-001",
    nama_kapal="KM Putri Sakinah",
    tanggal="26 Desember 2025",
    lokasi="Selat Padar, Labuan Bajo, NTT",
    jenis_insiden="Kapal terbalik/tenggelam",
    korban_jiwa=4,
    korban_luka=0,
    jumlah_penumpang=0,  # Data estimasi
    penyebab=[
        "Gelombang tinggi dan arus kuat di Selat Padar",
        "Kondisi cuaca buruk saat pelayaran",
        "Kemungkinan overload atau stabilitas kapal kurang memadai",
    ],
    faktor_kontribusi=[
        "Kapal tetap berlayar meskipun cuaca tidak mendukung",
        "Kurangnya pemantauan cuaca real-time",
        "Selat Padar dikenal memiliki arus kuat",
        "Musim hujan/angin (Desember) meningkatkan risiko",
        "Potensi kurangnya peralatan keselamatan yang memadai",
        "Penumpang asing (WN Spanyol) mungkin tidak familiar dengan kondisi lokal",
    ],
    pelajaran=[
        "Pemantauan cuaca real-time sangat penting sebelum dan selama berlayar",
        "Kapal wisata harus memiliki batasan operasional berdasarkan kondisi cuaca",
        "Briefing keselamatan wajib dilakukan, terutama untuk wisatawan asing",
        "Selat Padar memerlukan perhatian khusus karena arus kuat",
        "Musim tertentu (Des-Feb) memerlukan pembatasan pelayaran lebih ketat",
        "Sistem peringatan dini dan komunikasi harus selalu aktif",
    ],
    rekomendasi_pencegahan=[
        "Implementasi sistem monitoring cuaca otomatis untuk operator kapal",
        "Wajibkan pengecekan cuaca BMKG sebelum keberangkatan",
        "Tetapkan batas operasional kapal berdasarkan kondisi cuaca",
        "Pasang sensor gelombang dan arus di Selat Padar",
        "Tingkatkan pelatihan keselamatan bagi kru kapal wisata",
        "Wajibkan safety briefing multibahasa untuk penumpang asing",
        "Implementasi AIS (Automatic Identification System) di semua kapal wisata",
        "Bangun shelter point/titik aman di sepanjang rute wisata",
        "Terapkan sistem izin berlayar berbasis kondisi cuaca otomatis",
        "Tingkatkan patroli dan pengawasan di musim rawan (Des-Feb)",
    ],
)


# ============================================================
# DATA INSIDEN HISTORIS UNTUK PEMBELAJARAN
# ============================================================

INSIDEN_HISTORIS: List[InsidenMaritim] = [
    InsidenMaritim(
        id="INC-HIST-001",
        nama_kapal="KM Lestari Maju",
        tanggal="3 Juli 2018",
        lokasi="Selat Selayar, Sulawesi Selatan",
        jenis_insiden="Kapal tenggelam",
        korban_jiwa=34,
        jumlah_penumpang=188,
        penyebab=["Gelombang tinggi", "Kelebihan muatan"],
        pelajaran=["Pengendalian kapasitas penumpang sangat penting"],
    ),
    InsidenMaritim(
        id="INC-HIST-002",
        nama_kapal="KM Sinar Bangun",
        tanggal="18 Juni 2018",
        lokasi="Danau Toba, Sumatera Utara",
        jenis_insiden="Kapal tenggelam",
        korban_jiwa=166,
        jumlah_penumpang=200,
        penyebab=["Kelebihan penumpang", "Cuaca buruk", "Kapal tidak laik"],
        pelajaran=["Inspeksi kapal rutin sangat krusial", "Jangan berlayar saat overload"],
    ),
    InsidenMaritim(
        id="INC-HIST-003",
        nama_kapal="KM Zahro Express",
        tanggal="1 Januari 2017",
        lokasi="Kepulauan Seribu, Jakarta",
        jenis_insiden="Kebakaran kapal",
        korban_jiwa=23,
        jumlah_penumpang=230,
        penyebab=["Hubungan arus pendek listrik", "Kelebihan penumpang"],
        pelajaran=["Pemeriksaan instalasi listrik wajib dilakukan", "Kapasitas harus dipatuhi"],
    ),
]


def analisis_pola_insiden() -> Dict:
    """
    Analisis pola dari data insiden historis.
    Returns: Dictionary berisi pola dan statistik insiden.
    """
    semua_insiden = INSIDEN_HISTORIS + [INSIDEN_KM_PUTRI_SAKINAH]

    pola = {
        "total_insiden": len(semua_insiden),
        "total_korban_jiwa": sum(i.korban_jiwa for i in semua_insiden),
        "penyebab_umum": {},
        "faktor_berulang": [],
    }

    # Hitung frekuensi penyebab
    for insiden in semua_insiden:
        for penyebab in insiden.penyebab:
            lower = penyebab.lower()
            if "gelombang" in lower or "cuaca" in lower or "angin" in lower:
                pola["penyebab_umum"]["Cuaca Buruk"] = pola["penyebab_umum"].get("Cuaca Buruk", 0) + 1
            if "kelebihan" in lower or "overload" in lower or "kapasitas" in lower:
                pola["penyebab_umum"]["Kelebihan Muatan"] = pola["penyebab_umum"].get("Kelebihan Muatan", 0) + 1
            if "laik" in lower or "kondisi" in lower:
                pola["penyebab_umum"]["Kondisi Kapal"] = pola["penyebab_umum"].get("Kondisi Kapal", 0) + 1

    pola["faktor_berulang"] = [
        "Cuaca buruk menjadi faktor dominan dalam kecelakaan laut",
        "Kelebihan penumpang/muatan sering menjadi faktor kontribusi",
        "Kurangnya perawatan dan inspeksi kapal",
        "Minimnya kepatuhan terhadap regulasi keselamatan",
    ]

    return pola
