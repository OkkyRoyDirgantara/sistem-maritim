"""
Knowledge Base: Regulasi Keselamatan Maritim Indonesia
=====================================================
Berdasarkan peraturan dan standar keselamatan maritim yang berlaku.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class RegulasiBerlayar:
    """Regulasi keselamatan berlayar berdasarkan kondisi."""
    nama: str
    deskripsi: str
    syarat: Dict[str, any]
    sanksi: str = ""
    referensi: str = ""


# ============================================================
# REGULASI KESELAMATAN MARITIM
# ============================================================

REGULASI_KESELAMATAN: List[Dict] = [
    {
        "id": "REG-001",
        "nama": "Sertifikat Kelaikan Kapal",
        "deskripsi": "Setiap kapal wajib memiliki sertifikat kelaikan yang masih berlaku "
                     "sebelum beroperasi (PM 20/2015 tentang Standar Keselamatan Pelayaran).",
        "wajib": True,
        "kategori": "administrasi",
    },
    {
        "id": "REG-002",
        "nama": "Peralatan Keselamatan Minimum",
        "deskripsi": "Kapal penumpang wajib dilengkapi life jacket untuk 120% jumlah penumpang "
                     "dan kru, life raft, EPIRB, radio komunikasi, dan perlengkapan P3K.",
        "wajib": True,
        "kategori": "peralatan",
    },
    {
        "id": "REG-003",
        "nama": "Kapasitas Penumpang",
        "deskripsi": "Jumlah penumpang tidak boleh melebihi kapasitas yang tertera dalam "
                     "sertifikat kelaikan kapal.",
        "wajib": True,
        "kategori": "operasional",
    },
    {
        "id": "REG-004",
        "nama": "Kualifikasi Nakhoda",
        "deskripsi": "Nakhoda wajib memiliki sertifikat kompetensi sesuai ukuran dan jenis kapal. "
                     "Minimal SKK-60M untuk kapal wisata.",
        "wajib": True,
        "kategori": "sdm",
    },
    {
        "id": "REG-005",
        "nama": "Safety Briefing",
        "deskripsi": "Wajib dilakukan safety briefing kepada seluruh penumpang sebelum berlayar, "
                     "termasuk lokasi peralatan keselamatan dan prosedur evakuasi.",
        "wajib": True,
        "kategori": "operasional",
    },
    {
        "id": "REG-006",
        "nama": "Peringatan Cuaca BMKG",
        "deskripsi": "Kapal dilarang berlayar saat BMKG mengeluarkan peringatan cuaca ekstrem "
                     "atau gelombang tinggi > 2.5 meter untuk area pelayaran.",
        "wajib": True,
        "kategori": "cuaca",
    },
    {
        "id": "REG-007",
        "nama": "Komunikasi Darurat",
        "deskripsi": "Kapal wajib dilengkapi radio VHF dan dapat menghubungi stasiun pantai "
                     "serta SAR setiap saat selama pelayaran.",
        "wajib": True,
        "kategori": "komunikasi",
    },
    {
        "id": "REG-008",
        "nama": "Perawatan Berkala",
        "deskripsi": "Kapal wisata wajib menjalani perawatan berkala dan inspeksi tahunan "
                     "oleh pihak berwenang (Syahbandar).",
        "wajib": True,
        "kategori": "perawatan",
    },
]


# ============================================================
# KONDISI CUACA YANG MELARANG BERLAYAR
# ============================================================

BATAS_CUACA_BERLAYAR: Dict[str, Dict] = {
    "angin": {
        "aman": {"max_knot": 15, "deskripsi": "Angin sepoi hingga sedang"},
        "waspada": {"max_knot": 25, "deskripsi": "Angin kencang, waspada"},
        "bahaya": {"max_knot": 35, "deskripsi": "Angin sangat kencang, dilarang berlayar"},
        "ekstrem": {"max_knot": 999, "deskripsi": "Badai, semua pelayaran dihentikan"},
    },
    "gelombang": {
        "aman": {"max_meter": 1.0, "deskripsi": "Gelombang rendah"},
        "waspada": {"max_meter": 2.0, "deskripsi": "Gelombang sedang, perlu kewaspadaan"},
        "bahaya": {"max_meter": 3.5, "deskripsi": "Gelombang tinggi, kapal kecil dilarang"},
        "ekstrem": {"max_meter": 999, "deskripsi": "Gelombang sangat tinggi, semua dihentikan"},
    },
    "jarak_pandang": {
        "aman": {"min_nm": 3.0, "deskripsi": "Jarak pandang baik"},
        "waspada": {"min_nm": 1.0, "deskripsi": "Jarak pandang terbatas"},
        "bahaya": {"min_nm": 0.5, "deskripsi": "Jarak pandang sangat buruk"},
        "ekstrem": {"min_nm": 0.0, "deskripsi": "Tidak terlihat, dilarang berlayar"},
    },
    "arus": {
        "aman": {"max_knot": 2.0, "deskripsi": "Arus lemah"},
        "waspada": {"max_knot": 3.5, "deskripsi": "Arus sedang, hati-hati"},
        "bahaya": {"max_knot": 5.0, "deskripsi": "Arus kuat, berbahaya"},
        "ekstrem": {"max_knot": 999, "deskripsi": "Arus sangat kuat, dilarang"},
    },
}


# ============================================================
# PROSEDUR KESELAMATAN STANDAR
# ============================================================

PROSEDUR_KESELAMATAN: Dict[str, List[str]] = {
    "pra_keberangkatan": [
        "1. Periksa prakiraan cuaca BMKG untuk rute pelayaran",
        "2. Pastikan sertifikat kelaikan kapal masih berlaku",
        "3. Periksa kondisi mesin dan sistem navigasi",
        "4. Verifikasi jumlah penumpang tidak melebihi kapasitas",
        "5. Periksa ketersediaan dan kondisi peralatan keselamatan",
        "6. Pastikan stok BBM mencukupi untuk perjalanan + cadangan 30%",
        "7. Laporkan rencana pelayaran ke Syahbandar",
        "8. Lakukan safety briefing kepada semua penumpang",
        "9. Pastikan semua penumpang mengenakan life jacket",
        "10. Uji komunikasi radio dengan stasiun pantai",
    ],
    "selama_pelayaran": [
        "1. Monitor terus kondisi cuaca dan gelombang",
        "2. Jaga komunikasi radio tetap aktif",
        "3. Pantau posisi kapal dengan GPS",
        "4. Perhatikan tanda-tanda perubahan cuaca mendadak",
        "5. Jaga kecepatan sesuai kondisi perairan",
        "6. Hindari area berarus kuat dan perairan berbahaya",
        "7. Pastikan penumpang tetap di area yang aman",
        "8. Lakukan pengecekan berkala terhadap stabilitas kapal",
    ],
    "darurat_kapal_tenggelam": [
        "1. NAKHODA: Bunyikan alarm darurat",
        "2. Kirim sinyal mayday via radio VHF Channel 16",
        "3. Aktifkan EPIRB (Emergency Beacon)",
        "4. Pastikan semua penumpang mengenakan life jacket",
        "5. Turunkan life raft ke air",
        "6. Evakuasi penumpang dengan tertib (wanita & anak dulu)",
        "7. Bawa peralatan darurat (flare, air minum, P3K)",
        "8. Tetap dekat kapal kecuali berbahaya",
        "9. Gunakan flare saat melihat kapal/helikopter penyelamat",
        "10. Jaga ketenangan dan pantau kondisi korban",
    ],
    "darurat_cuaca_buruk": [
        "1. Kurangi kecepatan kapal",
        "2. Arahkan haluan kapal menghadap gelombang",
        "3. Pastikan semua penumpang mengenakan life jacket",
        "4. Minta penumpang masuk ke kabin/area terlindung",
        "5. Informasikan situasi ke stasiun pantai",
        "6. Cari pelabuhan/teluk terdekat untuk berlindung",
        "7. Amankan barang-barang yang dapat bergeser",
        "8. Siapkan peralatan darurat",
    ],
}


def cek_kepatuhan_regulasi(vessel_data: dict) -> List[Dict]:
    """
    Periksa kepatuhan kapal terhadap regulasi.
    Returns: List pelanggaran yang ditemukan.
    """
    pelanggaran = []

    if not vessel_data.get("sertifikat_laik_laut", False):
        pelanggaran.append({
            "regulasi": "REG-001",
            "pelanggaran": "Kapal tidak memiliki sertifikat kelaikan yang valid",
            "severity": "KRITIS",
        })

    kapasitas = vessel_data.get("kapasitas_penumpang", 0)
    penumpang = vessel_data.get("jumlah_penumpang", 0)
    if kapasitas > 0 and penumpang > kapasitas:
        pelanggaran.append({
            "regulasi": "REG-003",
            "pelanggaran": f"Kelebihan penumpang: {penumpang}/{kapasitas}",
            "severity": "TINGGI",
        })

    total_orang = penumpang + vessel_data.get("jumlah_crew", 0)
    life_jacket = vessel_data.get("jumlah_life_jacket", 0)
    if total_orang > 0 and life_jacket < total_orang:
        pelanggaran.append({
            "regulasi": "REG-002",
            "pelanggaran": f"Life jacket kurang: {life_jacket} untuk {total_orang} orang",
            "severity": "KRITIS",
        })

    return pelanggaran
