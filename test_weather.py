"""Quick test for real-time weather API."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.weather_api import ambil_cuaca_realtime, format_laporan_cuaca, konversi_ke_skenario

print("🌊 Mengambil data cuaca real-time untuk Selat Padar, Labuan Bajo...")
print()

data = ambil_cuaca_realtime()
if data:
    print("✅ Data berhasil diambil!")
    print()

    cuaca = data.get("cuaca", {})
    laut = data.get("laut", {})
    print(f"📍 Lokasi     : {data['lokasi']['nama']}")
    print(f"🕐 Timestamp  : {data['timestamp']}")
    print(f"🌡️  Suhu       : {cuaca.get('suhu_celsius', 'N/A')}°C")
    print(f"💨 Angin      : {cuaca.get('kecepatan_angin_knot', 'N/A')} knot")
    print(f"🌊 Gelombang  : {laut.get('tinggi_gelombang_m', 'N/A')} m")
    print(f"🌀 Arus       : {laut.get('kecepatan_arus_knot', 'N/A')} knot")
    print(f"👁️  Visibility : {cuaca.get('jarak_pandang_m', 'N/A')} m")
    print(f"🌧️  Hujan      : {cuaca.get('curah_hujan_mm', 'N/A')} mm")
    print(f"🔗 Sumber     : {data['sumber']}")
    print()

    laporan = format_laporan_cuaca(data)
    print("--- LAPORAN KESELAMATAN ---")
    print(f"Kondisi: {laporan['kondisi_cuaca']}")
    for p in laporan["parameter"]:
        print(f"  {p['status']}  {p['nama']}: {p['nilai']} — {p['deskripsi']}")
    print()
    print(f"📋 {laporan['rekomendasi_cepat']}")

    print()
    print("--- TEST MULTI-AGENT ---")
    skenario = konversi_ke_skenario(data)
    print(f"Skenario: {skenario['nama_skenario']}")

    from agents.orchestrator import AgentOrchestrator
    orch = AgentOrchestrator()
    hasil = orch.jalankan_semua_agent(skenario)
    kep = hasil["keputusan_akhir"]
    print(f"Keputusan: {kep['keputusan']}")
    print(f"Skor: {kep['skor_risiko_total']:.1f}/100")
    print(f"Level: {kep['level_risiko']}")
    print(f"Alerts: {len(hasil['semua_alert'])}")

    for nama, h in hasil["hasil_per_agent"].items():
        skor = h["hasil"].get("skor_risiko", 0)
        level = h["hasil"].get("level_risiko", "N/A")
        print(f"  {nama:12s}: Skor={skor:5.1f}  Level={level}")

    print()
    print("✅ ALL TESTS PASSED!")
else:
    print("❌ Gagal mengambil data cuaca. Periksa koneksi internet.")
