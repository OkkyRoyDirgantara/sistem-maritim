"""
Maritime Safety Intelligent Agent System (MSIAS)
================================================
Sistem Intelligent Agent untuk Pencegahan Kecelakaan Laut

Dikembangkan sebagai respons terhadap insiden:
  KM Putri Sakinah - Selat Padar, Labuan Bajo, NTT
  26 Desember 2025 - 4 korban jiwa (WN Spanyol)

Arsitektur: Multi-Agent System dengan BDI (Belief-Desire-Intention)
Agents:
  1. Weather Monitoring Agent     - Pemantauan cuaca & laut
  2. Vessel Inspection Agent      - Inspeksi kelayakan kapal
  3. Route Planning Agent         - Perencanaan rute aman
  4. Passenger Safety Agent       - Keselamatan penumpang
  5. Emergency Response Agent     - Kesiapan tanggap darurat

Penggunaan: python main.py
"""

import sys
import os
import time
from datetime import datetime

# Pastikan path root ada di sys.path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT_DIR)

from agents.orchestrator import AgentOrchestrator
from simulation.scenario import (
    SEMUA_SKENARIO,
    skenario_km_putri_sakinah,
    skenario_kondisi_aman,
    skenario_risiko_sedang,
    skenario_cuaca_realtime,
)
from knowledge_base.incident_data import INSIDEN_KM_PUTRI_SAKINAH, analisis_pola_insiden
from knowledge_base.maritime_rules import PROSEDUR_KESELAMATAN
from utils.weather_api import ambil_cuaca_realtime, format_laporan_cuaca

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich.columns import Columns
    from rich.tree import Tree
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich import box
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

# ============================================================
# DISPLAY FUNCTIONS
# ============================================================

if RICH_AVAILABLE:
    console = Console()

    def clear_screen():
        console.clear()

    def tampilkan_header():
        header_text = Text()
        header_text.append("⚓ MARITIME SAFETY INTELLIGENT AGENT SYSTEM (MSIAS) ⚓\n", style="bold cyan")
        header_text.append("━" * 60 + "\n", style="dim")
        header_text.append("Sistem Pencegahan Kecelakaan Laut Berbasis Multi-Agent\n", style="white")
        header_text.append(f"Tanggal: {datetime.now().strftime('%d %B %Y, %H:%M WIB')}\n", style="dim")
        header_text.append("━" * 60, style="dim")

        panel = Panel(
            header_text,
            border_style="cyan",
            box=box.DOUBLE,
            padding=(1, 2),
        )
        console.print(panel)

    def tampilkan_info_insiden():
        insiden = INSIDEN_KM_PUTRI_SAKINAH
        table = Table(
            title="📋 Referensi Insiden: KM Putri Sakinah",
            box=box.ROUNDED,
            border_style="red",
            title_style="bold red",
        )
        table.add_column("Parameter", style="bold", width=25)
        table.add_column("Detail", width=50)

        table.add_row("Nama Kapal", insiden.nama_kapal)
        table.add_row("Tanggal", insiden.tanggal)
        table.add_row("Lokasi", insiden.lokasi)
        table.add_row("Jenis Insiden", insiden.jenis_insiden)
        table.add_row("Korban Jiwa", f"[bold red]{insiden.korban_jiwa} orang (WN Spanyol)[/]")
        table.add_row("Penyebab", "\n".join(f"• {p}" for p in insiden.penyebab))

        console.print()
        console.print(table)

    def tampilkan_menu():
        console.print()
        menu = Panel(
            "[bold yellow]PILIH SKENARIO SIMULASI:[/]\n\n"
            "[1] 🔴 Rekonstruksi Insiden KM Putri Sakinah (Kondisi Berbahaya)\n"
            "[2] 🟢 Pelayaran Aman - Kondisi Ideal\n"
            "[3] 🟡 Pelayaran Risiko Sedang\n"
            "[4] � Analisis Cuaca Real-Time Labuan Bajo (LIVE)\n"
            "[5] 📊 Lihat Analisis Pola Insiden Historis\n"
            "[6] 📖 Lihat Prosedur Keselamatan\n"
            "[0] ❌ Keluar",
            title="[bold]Menu Utama[/]",
            border_style="yellow",
            box=box.ROUNDED,
            padding=(1, 2),
        )
        console.print(menu)

    def animasi_proses(pesan: str, durasi: float = 1.5):
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
            console=console,
        ) as progress:
            task = progress.add_task(pesan, total=None)
            time.sleep(durasi)

    def tampilkan_hasil_simulasi(skenario: dict, hasil: dict):
        """Tampilkan hasil simulasi dengan formatting yang kaya."""
        console.print()

        # === Judul Skenario ===
        console.print(Panel(
            f"[bold]{skenario['nama_skenario']}[/]\n\n{skenario['deskripsi']}",
            title="🎯 SKENARIO SIMULASI",
            border_style="magenta",
            box=box.DOUBLE,
        ))

        # === Proses Agent ===
        console.print()
        console.print("[bold cyan]🤖 Menjalankan Multi-Agent System...[/]")
        console.print()

        agents_info = [
            ("🌊 Weather Monitoring Agent", "Menganalisis cuaca & laut...", "cuaca"),
            ("🚢 Vessel Inspection Agent", "Memeriksa kelayakan kapal...", "kapal"),
            ("🗺️  Route Planning Agent", "Mengevaluasi keamanan rute...", "rute"),
            ("👥 Passenger Safety Agent", "Memeriksa keselamatan penumpang...", "penumpang"),
            ("🆘 Emergency Response Agent", "Mengevaluasi kesiapan darurat...", "darurat"),
        ]

        for icon_name, proses_msg, key in agents_info:
            animasi_proses(f"{icon_name}: {proses_msg}", 0.4)
            agent_hasil = hasil.get("hasil_per_agent", {}).get(key, {})
            skor = agent_hasil.get("hasil", {}).get("skor_risiko", 0)
            level = agent_hasil.get("hasil", {}).get("level_risiko", "RENDAH")
            alerts = len(agent_hasil.get("alerts", []))

            warna = _warna_level(level)
            console.print(
                f"  {icon_name}: Skor Risiko [{warna}]{skor:.0f}/100[/] "
                f"([{warna}]{level}[/]) "
                f"{'⚠️ ' + str(alerts) + ' alert' if alerts > 0 else '✅ OK'}"
            )

        # === KEPUTUSAN AKHIR ===
        console.print()
        keputusan = hasil.get("keputusan_akhir", {})
        skor_total = keputusan.get("skor_risiko_total", 0)
        level_total = keputusan.get("level_risiko", "RENDAH")
        warna_total = _warna_level(level_total)

        keputusan_panel = Panel(
            f"[bold {warna_total}]{keputusan.get('keputusan', 'N/A')}[/]\n\n"
            f"Skor Risiko Total: [{warna_total}]{skor_total:.1f}/100[/]\n"
            f"Level Risiko: [{warna_total}]{level_total}[/]\n\n"
            f"{hasil.get('risk_assessment', {}).get('alasan', '')}",
            title="[bold]⚖️ KEPUTUSAN AKHIR SISTEM[/]",
            border_style=warna_total,
            box=box.HEAVY,
            padding=(1, 2),
        )
        console.print(keputusan_panel)

        # === TABEL SKOR PER AGENT ===
        console.print()
        table_skor = Table(
            title="📊 Skor Risiko Per Agent",
            box=box.ROUNDED,
            border_style="blue",
        )
        table_skor.add_column("Agent", style="bold", width=30)
        table_skor.add_column("Skor", justify="center", width=10)
        table_skor.add_column("Level", justify="center", width=12)
        table_skor.add_column("Keputusan", width=30)

        keputusan_per_agent = keputusan.get("keputusan_per_agent", {})
        for icon_name, _, key in agents_info:
            agent_h = hasil.get("hasil_per_agent", {}).get(key, {}).get("hasil", {})
            skor_a = agent_h.get("skor_risiko", 0)
            level_a = agent_h.get("level_risiko", "RENDAH")
            warna_a = _warna_level(level_a)
            kep_a = keputusan_per_agent.get(key, "N/A")
            table_skor.add_row(
                icon_name,
                f"[{warna_a}]{skor_a:.0f}[/]",
                f"[{warna_a}]{level_a}[/]",
                kep_a,
            )

        console.print(table_skor)

        # === ALERTS ===
        semua_alert = hasil.get("semua_alert", [])
        if semua_alert:
            console.print()
            alert_tree = Tree("🔔 [bold red]ALERTS & PERINGATAN[/]")
            for alert in semua_alert:
                alert_tree.add(f"[yellow]{alert}[/]")
            console.print(alert_tree)

        # === REKOMENDASI ===
        semua_rek = hasil.get("semua_rekomendasi", [])
        if semua_rek:
            console.print()
            rek_tree = Tree("💡 [bold green]REKOMENDASI[/]")
            for rek in semua_rek:
                rek_tree.add(rek)
            console.print(rek_tree)

        # === ANALISIS RELEVANSI INSIDEN ===
        relevansi = hasil.get("analisis_relevansi_insiden", {})
        if relevansi:
            console.print()
            rel_table = Table(
                title="🔍 Analisis Relevansi dengan Insiden KM Putri Sakinah",
                box=box.ROUNDED,
                border_style="red",
            )
            rel_table.add_column("Parameter", style="bold", width=30)
            rel_table.add_column("Detail", width=45)

            rel_table.add_row("Insiden Referensi", str(relevansi.get("insiden_referensi", "")))
            rel_table.add_row("Lokasi", str(relevansi.get("lokasi_insiden", "")))
            rel_table.add_row("Korban", str(relevansi.get("korban_insiden", "")))

            kemiripan = relevansi.get("skor_kemiripan", 0)
            w_k = _warna_level("KRITIS" if kemiripan > 60 else "TINGGI" if kemiripan > 40 else "SEDANG")
            rel_table.add_row("Skor Kemiripan Kondisi", f"[{w_k}]{kemiripan}%[/]")

            faktor_serupa = relevansi.get("faktor_serupa", [])
            if faktor_serupa:
                rel_table.add_row(
                    "Faktor Serupa Insiden",
                    "\n".join(f"[red]⚠ {f}[/]" for f in faktor_serupa)
                )

            faktor_cegah = relevansi.get("faktor_tercegah", [])
            if faktor_cegah:
                rel_table.add_row(
                    "Faktor Tercegah oleh Agent",
                    "\n".join(f"[green]✅ {f}[/]" for f in faktor_cegah)
                )

            rel_table.add_row(
                "Pencegahan Aktif",
                f"{relevansi.get('pencegahan_aktif', 0)} dari {relevansi.get('total_rekomendasi_insiden', 0)} rekomendasi"
            )

            console.print(rel_table)

        # === Footer ===
        console.print()
        console.print(Panel(
            "[dim]Sistem ini menggunakan arsitektur Multi-Agent BDI "
            "(Belief-Desire-Intention)\n"
            "untuk menganalisis dan mencegah kecelakaan laut secara proaktif.[/]",
            border_style="dim",
        ))

    def tampilkan_analisis_pola():
        """Tampilkan analisis pola insiden historis."""
        pola = analisis_pola_insiden()

        console.print()
        console.print(Panel(
            "[bold]Analisis Pola Kecelakaan Laut di Indonesia[/]",
            border_style="blue",
            box=box.DOUBLE,
        ))

        table = Table(box=box.ROUNDED, border_style="blue")
        table.add_column("Statistik", style="bold", width=30)
        table.add_column("Nilai", width=40)

        table.add_row("Total Insiden Tercatat", str(pola["total_insiden"]))
        table.add_row("Total Korban Jiwa", f"[bold red]{pola['total_korban_jiwa']}[/]")
        table.add_row("", "")

        for penyebab, count in pola["penyebab_umum"].items():
            table.add_row(f"Penyebab: {penyebab}", f"{count} insiden")

        console.print(table)

        console.print()
        console.print("[bold yellow]Faktor Berulang:[/]")
        for f in pola["faktor_berulang"]:
            console.print(f"  • {f}")

        console.print()
        insiden = INSIDEN_KM_PUTRI_SAKINAH
        console.print("[bold green]Rekomendasi Pencegahan dari Insiden KM Putri Sakinah:[/]")
        for i, r in enumerate(insiden.rekomendasi_pencegahan, 1):
            console.print(f"  {i:2d}. {r}")

    def tampilkan_prosedur():
        """Tampilkan prosedur keselamatan."""
        console.print()
        console.print(Panel(
            "[bold]Prosedur Keselamatan Maritim[/]",
            border_style="green",
            box=box.DOUBLE,
        ))

        for judul, langkah in PROSEDUR_KESELAMATAN.items():
            console.print()
            judul_formatted = judul.replace("_", " ").title()
            console.print(f"[bold cyan]📋 {judul_formatted}[/]")
            console.print("─" * 50)
            for l in langkah:
                console.print(f"  {l}")

    def _warna_level(level: str) -> str:
        """Konversi level risiko ke warna."""
        return {
            "RENDAH": "green",
            "SEDANG": "yellow",
            "TINGGI": "red",
            "KRITIS": "bold red",
        }.get(level, "white")

else:
    # === FALLBACK TANPA RICH ===
    def clear_screen():
        os.system("clear" if os.name != "nt" else "cls")

    def tampilkan_header():
        print("=" * 65)
        print("  ⚓ MARITIME SAFETY INTELLIGENT AGENT SYSTEM (MSIAS) ⚓")
        print("=" * 65)
        print("  Sistem Pencegahan Kecelakaan Laut Berbasis Multi-Agent")
        print(f"  Tanggal: {datetime.now().strftime('%d %B %Y, %H:%M WIB')}")
        print("=" * 65)

    def tampilkan_info_insiden():
        insiden = INSIDEN_KM_PUTRI_SAKINAH
        print("\n--- Referensi Insiden: KM Putri Sakinah ---")
        print(f"  Kapal     : {insiden.nama_kapal}")
        print(f"  Tanggal   : {insiden.tanggal}")
        print(f"  Lokasi    : {insiden.lokasi}")
        print(f"  Korban    : {insiden.korban_jiwa} jiwa (WN Spanyol)")
        for p in insiden.penyebab:
            print(f"  Penyebab  : • {p}")

    def tampilkan_menu():
        print("\n--- PILIH SKENARIO SIMULASI ---")
        print("[1] Rekonstruksi Insiden KM Putri Sakinah (Berbahaya)")
        print("[2] Pelayaran Aman - Kondisi Ideal")
        print("[3] Pelayaran Risiko Sedang")
        print("[4] Analisis Cuaca Real-Time Labuan Bajo (LIVE)")
        print("[5] Lihat Analisis Pola Insiden Historis")
        print("[6] Lihat Prosedur Keselamatan")
        print("[0] Keluar")

    def animasi_proses(pesan, durasi=1.5):
        print(f"  ⏳ {pesan}")
        time.sleep(durasi * 0.3)

    def tampilkan_hasil_simulasi(skenario, hasil):
        print(f"\n{'='*65}")
        print(f"  SKENARIO: {skenario['nama_skenario']}")
        print(f"{'='*65}")
        print(skenario['deskripsi'])

        print("\n--- Menjalankan Agent ---")
        agents_info = [
            ("Weather Agent", "cuaca"),
            ("Vessel Agent", "kapal"),
            ("Route Agent", "rute"),
            ("Passenger Agent", "penumpang"),
            ("Emergency Agent", "darurat"),
        ]
        for name, key in agents_info:
            ah = hasil.get("hasil_per_agent", {}).get(key, {}).get("hasil", {})
            skor = ah.get("skor_risiko", 0)
            level = ah.get("level_risiko", "RENDAH")
            print(f"  {name}: Skor {skor:.0f}/100 ({level})")

        kep = hasil.get("keputusan_akhir", {})
        print(f"\n{'='*65}")
        print(f"  KEPUTUSAN AKHIR: {kep.get('keputusan', 'N/A')}")
        print(f"  Skor Total: {kep.get('skor_risiko_total', 0):.1f}/100")
        print(f"  Level: {kep.get('level_risiko', 'N/A')}")
        print(f"{'='*65}")

        for alert in hasil.get("semua_alert", []):
            print(f"  ALERT: {alert}")

        print("\n--- Rekomendasi ---")
        for r in hasil.get("semua_rekomendasi", []):
            print(f"  {r}")

        rel = hasil.get("analisis_relevansi_insiden", {})
        if rel:
            print(f"\n--- Relevansi Insiden KM Putri Sakinah ---")
            print(f"  Kemiripan: {rel.get('skor_kemiripan', 0)}%")
            for f in rel.get("faktor_serupa", []):
                print(f"  [SERUPA] {f}")
            for f in rel.get("faktor_tercegah", []):
                print(f"  [DICEGAH] {f}")

    def tampilkan_analisis_pola():
        pola = analisis_pola_insiden()
        print("\n--- Analisis Pola Insiden ---")
        print(f"  Total insiden: {pola['total_insiden']}")
        print(f"  Total korban: {pola['total_korban_jiwa']}")
        for k, v in pola["penyebab_umum"].items():
            print(f"  {k}: {v} insiden")
        for f in pola["faktor_berulang"]:
            print(f"  • {f}")

    def tampilkan_prosedur():
        print("\n--- Prosedur Keselamatan ---")
        for judul, langkah in PROSEDUR_KESELAMATAN.items():
            print(f"\n  {judul.replace('_', ' ').title()}")
            for l in langkah:
                print(f"    {l}")


# ============================================================
# MAIN
# ============================================================

def jalankan_analisis_cuaca_realtime():
    """Jalankan analisis cuaca real-time dan evaluasi keselamatan."""
    animasi_proses("📡 Menghubungi Open-Meteo API...", 1.0)

    data_api = ambil_cuaca_realtime()
    if data_api is None:
        if RICH_AVAILABLE:
            console.print(Panel(
                "[bold red]❌ Gagal mengambil data cuaca real-time.[/]\n\n"
                "Kemungkinan penyebab:\n"
                "• Tidak ada koneksi internet\n"
                "• API Open-Meteo sedang tidak tersedia\n"
                "• Timeout koneksi",
                title="Error",
                border_style="red",
            ))
        else:
            print("\n❌ Gagal mengambil data cuaca. Periksa koneksi internet.")
        return

    # === Tampilkan Laporan Cuaca ===
    laporan = format_laporan_cuaca(data_api)

    if RICH_AVAILABLE:
        console.print()
        console.print(Panel(
            f"[bold cyan]📡 DATA CUACA REAL-TIME[/]\n\n"
            f"[bold]📍 Lokasi:[/] {laporan['lokasi']}\n"
            f"[bold]🕐 Waktu:[/]  {laporan['timestamp']}\n"
            f"[bold]📊 Sumber:[/] {laporan['sumber']}",
            border_style="cyan",
            box=box.DOUBLE,
        ))

        # Info cuaca umum
        info_table = Table(box=box.ROUNDED, border_style="cyan", title="🌤️ Kondisi Umum")
        info_table.add_column("Parameter", style="bold", width=20)
        info_table.add_column("Nilai", width=30)
        info_table.add_row("Kondisi Cuaca", laporan["kondisi_cuaca"])
        info_table.add_row("Suhu Udara", laporan["suhu"])
        info_table.add_row("Kelembapan", laporan["kelembapan"])
        info_table.add_row("Tutupan Awan", laporan["tutupan_awan"])
        info_table.add_row("Curah Hujan", laporan["curah_hujan"])
        console.print(info_table)

        # Tabel parameter keselamatan
        console.print()
        param_table = Table(
            title="⚓ Parameter Keselamatan Pelayaran",
            box=box.ROUNDED,
            border_style="blue",
        )
        param_table.add_column("Parameter", style="bold", width=20)
        param_table.add_column("Nilai", width=25)
        param_table.add_column("Status", width=15)
        param_table.add_column("Keterangan", width=25)

        for p in laporan["parameter"]:
            status = p["status"]
            if "AMAN" in status:
                warna = "green"
            elif "WASPADA" in status:
                warna = "yellow"
            elif "BAHAYA" in status:
                warna = "red"
            else:
                warna = "bold red"

            param_table.add_row(
                p["nama"],
                p["nilai"],
                f"[{warna}]{status}[/]",
                p["deskripsi"],
            )

        console.print(param_table)

        # Rekomendasi cepat
        console.print()
        rek = laporan["rekomendasi_cepat"]
        if "DILARANG" in rek or "TUNDA" in rek:
            warna_rek = "red"
        elif "WASPADA" in rek:
            warna_rek = "yellow"
        else:
            warna_rek = "green"

        console.print(Panel(
            f"[bold {warna_rek}]{rek}[/]",
            title="📋 Rekomendasi Cepat (Berdasarkan Cuaca)",
            border_style=warna_rek,
            box=box.HEAVY,
        ))
    else:
        print(f"\n📍 Lokasi    : {laporan['lokasi']}")
        print(f"🕐 Waktu     : {laporan['timestamp']}")
        print(f"🌤️  Kondisi   : {laporan['kondisi_cuaca']}")
        print(f"🌡️  Suhu      : {laporan['suhu']}")
        print(f"💧 Kelembapan: {laporan['kelembapan']}")
        print(f"🌧️  Hujan     : {laporan['curah_hujan']}")
        for p in laporan["parameter"]:
            print(f"  {p['status']}  {p['nama']}: {p['nilai']} — {p['deskripsi']}")
        print(f"\n  📋 {laporan['rekomendasi_cepat']}")

    # === Tanyakan apakah ingin analisis penuh ===
    try:
        if RICH_AVAILABLE:
            lanjut = console.input(
                "\n[bold yellow]Jalankan analisis Multi-Agent penuh dengan cuaca ini? (y/n): [/]"
            )
        else:
            lanjut = input("\nJalankan analisis Multi-Agent penuh dengan cuaca ini? (y/n): ")
    except (KeyboardInterrupt, EOFError):
        return

    if lanjut.strip().lower() in ("y", "ya", "yes"):
        skenario = skenario_cuaca_realtime()
        if skenario is None:
            print("Gagal membuat skenario dari data cuaca.")
            return

        orchestrator = AgentOrchestrator()
        animasi_proses("Menginisialisasi Multi-Agent System...", 0.8)
        hasil = orchestrator.jalankan_semua_agent(skenario)
        tampilkan_hasil_simulasi(skenario, hasil)


def jalankan_simulasi(nomor_skenario: str):
    """Jalankan simulasi untuk skenario tertentu."""
    skenario_func = SEMUA_SKENARIO.get(nomor_skenario)
    if not skenario_func:
        print("Skenario tidak ditemukan.")
        return

    skenario = skenario_func()
    orchestrator = AgentOrchestrator()

    animasi_proses("Menginisialisasi Multi-Agent System...", 0.8)
    hasil = orchestrator.jalankan_semua_agent(skenario)

    tampilkan_hasil_simulasi(skenario, hasil)


def main():
    """Entry point utama."""
    while True:
        clear_screen()
        tampilkan_header()
        tampilkan_info_insiden()
        tampilkan_menu()

        try:
            if RICH_AVAILABLE:
                pilihan = console.input("\n[bold cyan]Pilihan Anda (0-6): [/]")
            else:
                pilihan = input("\nPilihan Anda (0-6): ")
        except (KeyboardInterrupt, EOFError):
            print("\n\nTerima kasih telah menggunakan MSIAS. Selamat berlayar dengan aman! ⚓")
            break

        pilihan = pilihan.strip()

        if pilihan == "0":
            print("\nTerima kasih telah menggunakan MSIAS. Selamat berlayar dengan aman! ⚓")
            break
        elif pilihan in ("1", "2", "3"):
            jalankan_simulasi(pilihan)
        elif pilihan == "4":
            jalankan_analisis_cuaca_realtime()
        elif pilihan == "5":
            tampilkan_analisis_pola()
        elif pilihan == "6":
            tampilkan_prosedur()
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

        try:
            if RICH_AVAILABLE:
                console.input("\n[dim]Tekan Enter untuk kembali ke menu...[/]")
            else:
                input("\nTekan Enter untuk kembali ke menu...")
        except (KeyboardInterrupt, EOFError):
            break


if __name__ == "__main__":
    main()
