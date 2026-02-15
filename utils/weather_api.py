"""
Weather API - Pengambilan Data Cuaca Real-Time
===============================================
Menggunakan Open-Meteo API (gratis, tanpa API key) untuk mendapatkan
kondisi cuaca dan laut terkini di area Labuan Bajo / Selat Padar.

Open-Meteo Marine API: https://open-meteo.com/en/docs/marine-weather-api
Open-Meteo Weather API: https://open-meteo.com/en/docs
"""

import json
import urllib.request
import urllib.error
from datetime import datetime
from typing import Dict, Optional, Tuple


# Koordinat Labuan Bajo / Selat Padar
LABUAN_BAJO_LAT = -8.45
LABUAN_BAJO_LON = 119.88

SELAT_PADAR_LAT = -8.65
SELAT_PADAR_LON = 119.60


def _fetch_json(url: str, timeout: int = 15) -> Optional[Dict]:
    """Fetch JSON dari URL dengan error handling."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "MSIAS/1.0"})
        print(f"  🔍 Mengambil data dari API: {url}")
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as e:
        print(f"  ⚠ Error koneksi: {e}")
        return None
    except json.JSONDecodeError:
        print("  ⚠ Error parsing data cuaca")
        return None
    except Exception as e:
        print(f"  ⚠ Error tidak terduga: {e}")
        return None


def ambil_cuaca_realtime(
    latitude: float = SELAT_PADAR_LAT,
    longitude: float = SELAT_PADAR_LON,
) -> Optional[Dict]:
    """
    Ambil data cuaca real-time dari Open-Meteo API.
    
    Returns:
        Dict dengan data cuaca terkini, atau None jika gagal.
    """
    # === 1. Weather API (angin, suhu, hujan, jarak pandang) ===
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,"
        f"weather_code,wind_speed_10m,wind_direction_10m,"
        f"wind_gusts_10m,cloud_cover,precipitation"
        f"&wind_speed_unit=kn"
        f"&timezone=Asia/Makassar"
    )

    # === 2. Marine API — gelombang dasar (selalu tersedia) ===
    marine_url = (
        f"https://marine-api.open-meteo.com/v1/marine?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current=wave_height,wave_direction,wave_period,"
        f"wind_wave_height,swell_wave_height"
        f"&timezone=Asia/Makassar"
    )

    # === 3. Marine API — arus laut (opsional, tidak semua lokasi tersedia) ===
    current_url = (
        f"https://marine-api.open-meteo.com/v1/marine?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current=ocean_current_velocity,ocean_current_direction"
        f"&timezone=Asia/Makassar"
    )

    weather_data = _fetch_json(weather_url)
    marine_data = _fetch_json(marine_url)
    current_data = _fetch_json(current_url)  # bisa None jika tidak tersedia

    if not weather_data and not marine_data:
        return None

    hasil = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S WITA"),
        "lokasi": {
            "nama": "Selat Padar, Labuan Bajo, NTT",
            "latitude": latitude,
            "longitude": longitude,
        },
        "cuaca": {},
        "laut": {},
        "sumber": "Open-Meteo API (open-meteo.com)",
    }

    # Parse weather data
    if weather_data and "current" in weather_data:
        current = weather_data["current"]
        hasil["cuaca"] = {
            "suhu_celsius": current.get("temperature_2m", 30.0),
            "kelembapan_persen": current.get("relative_humidity_2m", 70.0),
            "kecepatan_angin_knot": current.get("wind_speed_10m", 0.0),
            "arah_angin_degree": current.get("wind_direction_10m", 0.0),
            "hembusan_angin_knot": current.get("wind_gusts_10m", 0.0),
            "tutupan_awan_persen": current.get("cloud_cover", 0.0),
            "jarak_pandang_m": 20000.0,  # estimasi dari tutupan awan & hujan
            "curah_hujan_mm": current.get("precipitation", 0.0),
            "kode_cuaca": current.get("weather_code", 0),
        }
        # Estimasi jarak pandang dari curah hujan dan tutupan awan
        hujan = hasil["cuaca"]["curah_hujan_mm"]
        awan = hasil["cuaca"]["tutupan_awan_persen"]
        if hujan > 10:
            hasil["cuaca"]["jarak_pandang_m"] = 2000.0
        elif hujan > 5:
            hasil["cuaca"]["jarak_pandang_m"] = 5000.0
        elif hujan > 1:
            hasil["cuaca"]["jarak_pandang_m"] = 8000.0
        elif awan > 90:
            hasil["cuaca"]["jarak_pandang_m"] = 10000.0
        elif awan > 70:
            hasil["cuaca"]["jarak_pandang_m"] = 15000.0

    # Parse marine data (gelombang)
    if marine_data and "current" in marine_data:
        current_m = marine_data["current"]
        hasil["laut"] = {
            "tinggi_gelombang_m": current_m.get("wave_height", 0.5),
            "arah_gelombang_degree": current_m.get("wave_direction", 0.0),
            "periode_gelombang_detik": current_m.get("wave_period", 5.0),
            "tinggi_gelombang_angin_m": current_m.get("wind_wave_height", 0.0),
            "tinggi_swell_m": current_m.get("swell_wave_height", 0.0),
            "kecepatan_arus_knot": 1.0,  # default estimasi
            "arah_arus_degree": 0.0,
        }

    # Parse ocean current jika tersedia
    if current_data and "current" in current_data:
        cur = current_data["current"]
        vel = cur.get("ocean_current_velocity")
        dirn = cur.get("ocean_current_direction")
        if vel is not None:
            hasil["laut"]["kecepatan_arus_knot"] = _kmh_to_knot(vel)
            hasil["laut"]["arus_dari_api"] = True
        if dirn is not None:
            hasil["laut"]["arah_arus_degree"] = dirn
    else:
        # Estimasi arus di Selat Padar berdasarkan angin
        if hasil.get("cuaca"):
            angin = hasil["cuaca"].get("kecepatan_angin_knot", 10)
            # Arus permukaan ≈ 2-3% kecepatan angin di perairan sempit
            hasil["laut"]["kecepatan_arus_knot"] = round(max(1.0, angin * 0.08), 1)
            hasil["laut"]["arus_estimasi"] = True

    return hasil


def _ms_to_knot(ms: Optional[float]) -> float:
    """Konversi m/s ke knot."""
    if ms is None:
        return 0.0
    return round(ms * 1.94384, 1)


def _kmh_to_knot(kmh: Optional[float]) -> float:
    """Konversi km/h ke knot (default unit Marine API untuk arus)."""
    if kmh is None:
        return 0.0
    return round(kmh * 0.539957, 1)


def _m_to_nm(meter: Optional[float]) -> float:
    """Konversi meter ke nautical miles."""
    if meter is None:
        return 10.0
    return round(meter / 1852.0, 1)


def _kode_cuaca_ke_kondisi(code: int) -> str:
    """Konversi WMO weather code ke kondisi cuaca sistem."""
    if code in (0, 1):
        return "CERAH"
    elif code in (2, 3):
        return "BERAWAN"
    elif code in (51, 53, 61):
        return "HUJAN_RINGAN"
    elif code in (55, 63, 65, 80, 81):
        return "HUJAN_LEBAT"
    elif code in (95, 96, 99):
        return "BADAI"
    elif code in (45, 48):
        return "KABUT"
    else:
        return "BERAWAN"


def _kode_cuaca_ke_deskripsi(code: int) -> str:
    """Konversi WMO weather code ke deskripsi bahasa Indonesia."""
    deskripsi = {
        0: "Cerah ☀️",
        1: "Sebagian besar cerah 🌤️",
        2: "Berawan sebagian ⛅",
        3: "Berawan mendung ☁️",
        45: "Berkabut 🌫️",
        48: "Kabut tebal dengan embun beku 🌫️",
        51: "Gerimis ringan 🌦️",
        53: "Gerimis sedang 🌦️",
        55: "Gerimis lebat 🌧️",
        61: "Hujan ringan 🌧️",
        63: "Hujan sedang 🌧️",
        65: "Hujan lebat 🌧️",
        71: "Salju ringan ❄️",
        73: "Salju sedang ❄️",
        75: "Salju lebat ❄️",
        80: "Hujan singkat ringan 🌦️",
        81: "Hujan singkat sedang 🌧️",
        82: "Hujan singkat lebat ⛈️",
        95: "Badai petir ⛈️",
        96: "Badai petir dengan hujan es ringan ⛈️",
        99: "Badai petir dengan hujan es berat ⛈️",
    }
    return deskripsi.get(code, f"Kode cuaca: {code}")


def konversi_ke_skenario(data_api: Dict) -> Dict:
    """
    Konversi data API real-time menjadi format skenario yang kompatibel
    dengan sistem Agent MSIAS.
    
    Data cuaca diambil dari API real-time.
    Data kapal menggunakan template kapal wisata standar (asumsi layak).
    """
    cuaca = data_api.get("cuaca", {})
    laut = data_api.get("laut", {})
    
    kode_cuaca = cuaca.get("kode_cuaca", 0)
    kecepatan_angin = cuaca.get("kecepatan_angin_knot", 10.0)
    tinggi_gelombang = laut.get("tinggi_gelombang_m", 0.5)
    jarak_pandang_nm = _m_to_nm(cuaca.get("jarak_pandang_m", 20000))
    kecepatan_arus = laut.get("kecepatan_arus_knot", 1.0)
    curah_hujan = cuaca.get("curah_hujan_mm", 0.0)
    
    # Tentukan kondisi laut berdasarkan tinggi gelombang (Douglas Scale)
    if tinggi_gelombang <= 0.1:
        kondisi_laut = "TENANG"
    elif tinggi_gelombang <= 0.5:
        kondisi_laut = "BERGELOMBANG_HALUS"
    elif tinggi_gelombang <= 1.25:
        kondisi_laut = "BERGELOMBANG_RINGAN"
    elif tinggi_gelombang <= 2.5:
        kondisi_laut = "BERGELOMBANG_SEDANG"
    elif tinggi_gelombang <= 4.0:
        kondisi_laut = "BERGELOMBANG_KASAR"
    else:
        kondisi_laut = "BERGELOMBANG_SANGAT_KASAR"

    bulan_sekarang = datetime.now().strftime("%B")
    bulan_indo = {
        "January": "Januari", "February": "Februari", "March": "Maret",
        "April": "April", "May": "Mei", "June": "Juni",
        "July": "Juli", "August": "Agustus", "September": "September",
        "October": "Oktober", "November": "November", "December": "Desember",
    }

    timestamp = data_api.get("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M"))
    
    skenario = {
        "nama_skenario": f"📡 Analisis Cuaca Real-Time Labuan Bajo ({timestamp})",
        "deskripsi": (
            f"Data cuaca LIVE dari Open-Meteo API untuk area Selat Padar.\n"
            f"Koordinat: {data_api['lokasi']['latitude']}°S, {data_api['lokasi']['longitude']}°E\n"
            f"Kondisi cuaca: {_kode_cuaca_ke_deskripsi(kode_cuaca)}\n"
            f"Sumber data: {data_api.get('sumber', 'Open-Meteo API')}"
        ),
        "cuaca": {
            "kondisi": _kode_cuaca_ke_kondisi(kode_cuaca),
            "kecepatan_angin_knot": round(kecepatan_angin, 1),
            "tinggi_gelombang_m": round(tinggi_gelombang, 1),
            "jarak_pandang_nm": round(jarak_pandang_nm, 1),
            "kecepatan_arus_knot": round(kecepatan_arus, 1),
            "curah_hujan_mm": round(curah_hujan, 1),
            "suhu_air_celsius": 28.0,
            "kondisi_laut": kondisi_laut,
            "bulan": bulan_indo.get(bulan_sekarang, bulan_sekarang),
            "pasang_surut_status": "pasang",
            "arah_angin_degree": cuaca.get("arah_angin_degree", 180),
            "arah_arus_degree": laut.get("arah_arus_degree", 90),
        },
        # Kapal wisata standar Labuan Bajo (asumsi memenuhi standar)
        "kapal": {
            "nama": "KM Wisata Standar",
            "tipe": "Kapal Wisata",
            "usia_kapal": 8,
            "kapasitas_penumpang": 35,
            "jumlah_penumpang": 25,
            "jumlah_crew": 5,
            "kondisi_mesin_persen": 85,
            "kondisi_lambung_persen": 82,
            "sertifikat_laik_laut": True,
            "nakhoda_bersertifikat": True,
            "crew_terlatih_persen": 80,
            "peralatan": {
                "jumlah_life_jacket": 40,
                "jumlah_life_raft": 2,
                "jumlah_fire_extinguisher": 3,
                "ada_epirb": True,
                "ada_radio_komunikasi": True,
                "ada_gps": True,
                "ada_radar": True,
                "ada_first_aid_kit": True,
                "ada_flare": True,
                "kondisi_persen": 85,
            },
        },
        "rute": {
            "tujuan": "Pulau Padar",
            "melewati_selat_padar": True,
            "waktu_keberangkatan": datetime.now().strftime("%H:%M"),
            "latitude": SELAT_PADAR_LAT,
            "longitude": SELAT_PADAR_LON,
        },
        "penumpang": {
            "jumlah_total": 25,
            "jumlah_asing": 8,
            "jumlah_anak": 2,
            "jumlah_lansia": 1,
            "safety_briefing_done": True,
            "briefing_multibahasa": True,
            "semua_pakai_life_jacket": True,
            "manifest_tercatat": True,
            "info_darurat_diberikan": True,
            "nationalitas_asing": ["Spanyol", "Australia", "Jepang"],
        },
        "darurat": {
            "radio_teruji": True,
            "ada_handphone_darurat": True,
            "crew_latihan_darurat": True,
            "prosedur_darurat_tersedia": True,
            "drill_terakhir": "2 bulan lalu",
            "jarak_ke_pelabuhan_nm": 12,
            "jarak_ke_shelter_nm": 2,
            "coverage_sinyal": True,
        },
    }

    return skenario


def format_laporan_cuaca(data_api: Dict) -> Dict:
    """
    Format data API menjadi laporan cuaca yang mudah dibaca.
    Returns dict berisi informasi terstruktur untuk ditampilkan.
    """
    cuaca = data_api.get("cuaca", {})
    laut = data_api.get("laut", {})
    
    kode = cuaca.get("kode_cuaca", 0)
    angin = cuaca.get("kecepatan_angin_knot", 0)
    hembusan = cuaca.get("hembusan_angin_knot", 0)
    gelombang = laut.get("tinggi_gelombang_m", 0)
    arus = laut.get("kecepatan_arus_knot", 0)
    jarak_pandang = _m_to_nm(cuaca.get("jarak_pandang_m", 20000))
    hujan = cuaca.get("curah_hujan_mm", 0)

    # Evaluasi per parameter
    def eval_angin(v):
        if v <= 15: return "🟢 AMAN", "Angin tenang"
        elif v <= 25: return "🟡 WASPADA", "Angin cukup kencang"
        elif v <= 35: return "🟠 BAHAYA", "Angin kencang berbahaya"
        else: return "🔴 EKSTREM", "Badai, dilarang berlayar"

    def eval_gelombang(v):
        if v <= 1.0: return "🟢 AMAN", "Laut tenang"
        elif v <= 2.0: return "🟡 WASPADA", "Gelombang sedang"
        elif v <= 3.5: return "🟠 BAHAYA", "Gelombang tinggi"
        else: return "🔴 EKSTREM", "Gelombang sangat tinggi"

    def eval_arus(v):
        if v <= 2.0: return "🟢 AMAN", "Arus lemah"
        elif v <= 3.5: return "🟡 WASPADA", "Arus cukup kuat"
        elif v <= 5.0: return "🟠 BAHAYA", "Arus kuat berbahaya"
        else: return "🔴 EKSTREM", "Arus sangat kuat"

    def eval_jarak_pandang(v):
        if v >= 3.0: return "🟢 AMAN", "Pandangan jelas"
        elif v >= 1.0: return "🟡 WASPADA", "Jarak pandang terbatas"
        elif v >= 0.5: return "🟠 BAHAYA", "Jarak pandang buruk"
        else: return "🔴 EKSTREM", "Hampir nol visibilitas"

    status_angin, desc_angin = eval_angin(angin)
    status_gelombang, desc_gelombang = eval_gelombang(gelombang)
    status_arus, desc_arus = eval_arus(arus)
    status_vis, desc_vis = eval_jarak_pandang(jarak_pandang)

    # Keputusan cepat
    all_status = [status_angin, status_gelombang, status_arus, status_vis]
    if any("EKSTREM" in s for s in all_status):
        rekomendasi = "🚫 DILARANG BERLAYAR — Kondisi ekstrem terdeteksi"
    elif any("BAHAYA" in s for s in all_status):
        rekomendasi = "⏸️ TUNDA PELAYARAN — Kondisi berbahaya terdeteksi"
    elif any("WASPADA" in s for s in all_status):
        rekomendasi = "⚠️ BERLAYAR DENGAN WASPADA — Ada parameter berisiko"
    else:
        rekomendasi = "✅ AMAN UNTUK BERLAYAR — Semua parameter dalam batas aman"

    return {
        "timestamp": data_api.get("timestamp", ""),
        "lokasi": data_api.get("lokasi", {}).get("nama", "Selat Padar"),
        "kondisi_cuaca": _kode_cuaca_ke_deskripsi(kode),
        "suhu": f"{cuaca.get('suhu_celsius', 30)}°C",
        "kelembapan": f"{cuaca.get('kelembapan_persen', 70)}%",
        "tutupan_awan": f"{cuaca.get('tutupan_awan_persen', 0)}%",
        "curah_hujan": f"{hujan} mm",
        "parameter": [
            {
                "nama": "Kecepatan Angin",
                "nilai": f"{angin} knot (hembusan: {hembusan} knot)",
                "status": status_angin,
                "deskripsi": desc_angin,
                "arah": f"{cuaca.get('arah_angin_degree', 0)}°",
            },
            {
                "nama": "Tinggi Gelombang",
                "nilai": f"{gelombang} m",
                "status": status_gelombang,
                "deskripsi": desc_gelombang,
                "detail": f"Gelombang angin: {laut.get('tinggi_gelombang_angin_m', 0)}m, Swell: {laut.get('tinggi_swell_m', 0)}m",
            },
            {
                "nama": "Kecepatan Arus",
                "nilai": f"{arus} knot",
                "status": status_arus,
                "deskripsi": desc_arus,
                "arah": f"{laut.get('arah_arus_degree', 0)}°",
            },
            {
                "nama": "Jarak Pandang",
                "nilai": f"{jarak_pandang} NM ({cuaca.get('jarak_pandang_m', 0)/1000:.0f} km)",
                "status": status_vis,
                "deskripsi": desc_vis,
            },
        ],
        "rekomendasi_cepat": rekomendasi,
        "sumber": data_api.get("sumber", "Open-Meteo API"),
    }


# ============================================================
# Standalone test
# ============================================================
if __name__ == "__main__":
    print("🌊 Mengambil data cuaca real-time untuk Selat Padar...")
    print()
    
    data = ambil_cuaca_realtime()
    if data:
        laporan = format_laporan_cuaca(data)
        print(f"📍 Lokasi    : {laporan['lokasi']}")
        print(f"🕐 Waktu     : {laporan['timestamp']}")
        print(f"🌤️  Kondisi   : {laporan['kondisi_cuaca']}")
        print(f"🌡️  Suhu      : {laporan['suhu']}")
        print(f"💧 Kelembapan: {laporan['kelembapan']}")
        print(f"🌧️  Curah Hujan: {laporan['curah_hujan']}")
        print()
        
        for p in laporan["parameter"]:
            print(f"  {p['status']}  {p['nama']}: {p['nilai']} — {p['deskripsi']}")
        
        print()
        print(f"  📋 {laporan['rekomendasi_cepat']}")
    else:
        print("❌ Gagal mengambil data cuaca. Periksa koneksi internet.")
