# 📋 DOKUMENTASI TEKNIS & OPERASIONAL
# Maritime Safety Intelligent Agent System (MSIAS)

---

## 📌 INFORMASI UMUM

| Item | Detail |
|---|---|
| **Nama Sistem** | Maritime Safety Intelligent Agent System (MSIAS) |
| **Versi** | 1.1.0 |
| **Bahasa Pemrograman** | Python 3.9+ |
| **Library Utama** | `rich` (terminal UI), Python Standard Library, Open-Meteo API (cuaca real-time) |
| **Arsitektur AI** | Multi-Agent System + BDI (Belief-Desire-Intention) |
| **Domain** | Keselamatan Maritim / Pencegahan Kecelakaan Laut |
| **Studi Kasus** | Insiden KM Putri Sakinah, Selat Padar, Labuan Bajo, NTT (26 Desember 2025) — 4 korban jiwa WN Spanyol |

---

## 1. LATAR BELAKANG & TUJUAN

### 1.1 Latar Belakang
Pada tanggal **26 Desember 2025**, kapal wisata **KM Putri Sakinah** mengalami kecelakaan di perairan **Selat Padar, Labuan Bajo, NTT**, yang menewaskan **4 warga negara Spanyol**. Insiden ini diduga disebabkan oleh kombinasi faktor:
- Cuaca buruk (gelombang tinggi, arus kuat) pada musim hujan
- Kapal tetap berlayar meskipun kondisi tidak mendukung
- Kurangnya pemantauan cuaca dan kesiapan keselamatan
- Penumpang asing yang tidak familiar dengan kondisi lokal

### 1.2 Tujuan Sistem
Mengembangkan **Intelligent Agent** yang dapat:
1. **Mencegah** pelayaran dalam kondisi berbahaya secara proaktif
2. **Mendeteksi** faktor-faktor risiko sebelum keberangkatan
3. **Merekomendasikan** tindakan pencegahan dan rute alternatif
4. **Meminimalkan** kemungkinan terulangnya kecelakaan serupa

---

## 2. ARSITEKTUR SISTEM

### 2.1 Paradigma: Multi-Agent System (MAS)
Sistem ini menggunakan pendekatan **Multi-Agent System** dimana beberapa agent otonom bekerja sama untuk mencapai tujuan bersama (keselamatan pelayaran). Setiap agent memiliki spesialisasi domain masing-masing dan dikoordinasikan oleh sebuah **Orchestrator**.

### 2.2 Model Agent: BDI (Belief-Desire-Intention)
Setiap agent mengimplementasikan arsitektur **BDI**, sebuah model kognitif agent yang terdiri dari:

| Komponen | Penjelasan | Contoh dalam Sistem |
|---|---|---|
| **Belief** | Pengetahuan/persepsi agent tentang lingkungan saat ini | "Kecepatan angin = 28 knot", "Life jacket = 25 buah" |
| **Desire** | Tujuan yang ingin dicapai agent | "Memastikan cuaca aman untuk berlayar" |
| **Intention** | Rencana aksi konkret yang dipilih agent | "BATALKAN_PELAYARAN karena badai" |

### 2.3 Siklus Agent (Perceive → Deliberate → Act)
Setiap agent menjalankan 3 tahap:

```
┌──────────────────────────────────────────────────────────┐
│                    SIKLUS AGENT BDI                      │
│                                                          │
│   ┌───────────┐    ┌─────────────┐    ┌───────────┐     │
│   │ PERCEIVE  │ →  │ DELIBERATE  │ →  │    ACT    │     │
│   │           │    │             │    │           │     │
│   │ Mengamati │    │ Mengevaluasi│    │ Mengambil │     │
│   │ lingkung- │    │ beliefs vs  │    │ keputusan │     │
│   │ an, update│    │ desires,    │    │ & eksekusi│     │
│   │ beliefs   │    │ tentukan    │    │ intentions│     │
│   │           │    │ intentions  │    │           │     │
│   └───────────┘    └─────────────┘    └───────────┘     │
└──────────────────────────────────────────────────────────┘
```

1. **Perceive**: Agent membaca data environment (cuaca, kapal, rute, dll.) dan meng-update beliefs-nya
2. **Deliberate**: Agent mengevaluasi beliefs terhadap desires (tujuan), menghitung skor risiko, menentukan intentions (rencana aksi), dan menghasilkan rekomendasi
3. **Act**: Agent mengeksekusi keputusan berdasarkan hasil deliberasi

### 2.4 Diagram Arsitektur Keseluruhan

```
                    ┌──────────────────────────┐
                    │       MAIN (UI/CLI)       │
                    │   Terminal Interface       │
                    │   (Rich Library)           │
                    └────────────┬───────────────┘
                                 │
                    ┌────────────▼───────────────┐
                    │    AGENT ORCHESTRATOR       │
                    │  Koordinasi & Integrasi     │
                    │  Keputusan Akhir            │
                    └──┬───┬───┬───┬───┬─────────┘
           ┌───────────┘   │   │   │   └────────────┐
           │           ┌───┘   │   └───┐             │
           ▼           ▼       ▼       ▼             ▼
    ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
    │ WEATHER  │ │ VESSEL   │ │  ROUTE   │ │PASSENGER │ │EMERGENCY │
    │ MONITOR  │ │INSPECTION│ │ PLANNING │ │  SAFETY  │ │ RESPONSE │
    │  AGENT   │ │  AGENT   │ │  AGENT   │ │  AGENT   │ │  AGENT   │
    └──────┬───┘ └──────┬───┘ └──────┬───┘ └──────┬───┘ └──────┬───┘
           │            │            │            │            │
           └────────────┴────────┬───┴────────────┴────────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              ▼                  ▼                  ▼
    ┌──────────────┐  ┌──────────────────┐  ┌──────────────┐
    │ KNOWLEDGE    │  │     MODELS       │  │  SIMULATION  │
    │    BASE      │  │                  │  │              │
    │              │  │ • Vessel         │  │ • KM Putri   │
    │ • Regulasi   │  │ • Weather        │  │   Sakinah    │
    │ • Insiden    │  │ • Risk           │  │ • Aman       │
    │ • Selat Padar│  │                  │  │ • Sedang     │
    └──────────────┘  └──────────────────┘  │ • Real-Time  │
                                            └──────┬───────┘
                                                   │
                                          ┌────────▼────────┐
                                          │  📡 WEATHER API  │
                                          │   (Open-Meteo)   │
                                          │  • Cuaca LIVE    │
                                          │  • Gelombang     │
                                          │  • Arus laut     │
                                          └─────────────────┘
```

---

## 3. KOMPONEN SISTEM (DETAIL)

### 3.1 Struktur Folder

```
ai/
├── main.py                              # Entry point, Terminal UI
├── config.py                            # Konfigurasi global & enum
├── requirements.txt                     # Dependensi (rich)
├── DOKUMENTASI.md                       # ← File ini
│
├── agents/                              # Modul Intelligent Agents
│   ├── __init__.py
│   ├── base_agent.py                    # Base class BDI Agent (Abstract)
│   ├── weather_agent.py                 # Agent Pemantau Cuaca
│   ├── vessel_inspection_agent.py       # Agent Inspeksi Kapal
│   ├── route_planning_agent.py          # Agent Perencanaan Rute
│   ├── passenger_safety_agent.py        # Agent Keselamatan Penumpang
│   ├── emergency_response_agent.py      # Agent Tanggap Darurat
│   └── orchestrator.py                  # Koordinator Semua Agent
│
├── models/                              # Data Models
│   ├── __init__.py
│   ├── vessel.py                        # Model Kapal, Peralatan, Crew
│   ├── weather.py                       # Model Cuaca & Kondisi Laut
│   └── risk.py                          # Model Penilaian Risiko
│
├── knowledge_base/                      # Basis Pengetahuan
│   ├── __init__.py
│   ├── maritime_rules.py                # Regulasi Keselamatan Maritim
│   ├── incident_data.py                 # Data Insiden KM Putri Sakinah
│   └── padar_strait.py                  # Data Perairan Selat Padar
│
├── simulation/                          # Simulasi
│   ├── __init__.py
│   └── scenario.py                      # Skenario Simulasi (4 skenario)
│
└── utils/                               # Utilitas
    ├── __init__.py
    ├── logger.py                        # Sistem Logging
    └── weather_api.py                   # 📡 Integrasi Cuaca Real-Time (Open-Meteo API)
```

### 3.2 File `config.py` — Konfigurasi Sistem

File ini berisi seluruh konfigurasi dan konstanta yang digunakan sistem.

**Enum yang didefinisikan:**

| Enum | Nilai | Kegunaan |
|---|---|---|
| `RiskLevel` | RENDAH, SEDANG, TINGGI, KRITIS | Klasifikasi level risiko |
| `AgentStatus` | AKTIF, NONAKTIF, MONITORING, ALERT | Status operasional agent |
| `WeatherCondition` | CERAH, BERAWAN, HUJAN_RINGAN, HUJAN_LEBAT, BADAI, KABUT | Kondisi cuaca |
| `SeaState` | TENANG → BERGELOMBANG_EKSTREM (0-8) | Skala Douglas Sea Scale |

**Threshold keselamatan:**

| Parameter | Nilai Batas | Satuan |
|---|---|---|
| Kecepatan angin maksimal | 25.0 | Knot |
| Tinggi gelombang maksimal | 2.5 | Meter |
| Jarak pandang minimal | 1.0 | Nautical Miles |
| Kapasitas penumpang | 100 | % |
| Rasio life jacket minimal | 1.2 (120%) | Rasio |
| Usia kapal maksimal | 25 | Tahun |
| Crew terlatih minimal | 80 | % |

**Bobot risiko per faktor:**

| Faktor | Bobot |
|---|---|
| Cuaca | 25% |
| Kondisi Kapal | 25% |
| Rute | 20% |
| Penumpang | 15% |
| Kesiapan Darurat | 15% |

---

### 3.3 `agents/base_agent.py` — Base Agent (Abstract Class)

Kelas abstrak yang menjadi fondasi semua agent. Mengimplementasikan:

- **Dataclass `Belief`**: Menyimpan key-value pengetahuan agent beserta confidence level dan timestamp
- **Dataclass `Desire`**: Menyimpan tujuan agent beserta prioritas
- **Dataclass `Intention`**: Menyimpan rencana aksi beserta status (pending/executing/completed/failed)
- **Class `BaseAgent`**: Abstract base class dengan metode:
  - `perceive(environment)` — Abstract: mengamati lingkungan
  - `deliberate()` — Abstract: mengevaluasi dan menentukan aksi
  - `act()` — Abstract: mengeksekusi keputusan
  - `run(environment)` — Menjalankan siklus lengkap Perceive→Deliberate→Act
  - `update_belief()`, `add_intention()`, `add_alert()`, `add_rekomendasi()`
  - `get_risk_level(skor)` — Konversi skor numerik ke level risiko

**Pemetaan skor ke level risiko:**

| Skor | Level |
|---|---|
| 0 – 25 | RENDAH 🟢 |
| 26 – 50 | SEDANG 🟡 |
| 51 – 75 | TINGGI 🟠 |
| 76 – 100 | KRITIS 🔴 |

---

### 3.4 Lima (5) Intelligent Agent

#### 3.4.1 🌊 Weather Monitoring Agent (`weather_agent.py`)

**Tujuan**: Memantau dan menganalisis kondisi cuaca serta laut untuk menentukan kelayakan pelayaran.

**Beliefs yang diamati:**
- Kecepatan angin (knot)
- Tinggi gelombang (meter)
- Jarak pandang (nautical miles)
- Kecepatan arus (knot)
- Kondisi cuaca umum
- Bulan (untuk analisis musiman)
- Status pasang surut

**Aturan evaluasi (Deliberate):**

| Parameter | Aman | Waspada | Bahaya | Ekstrem |
|---|---|---|---|---|
| Angin | ≤ 15 knot | 15-25 knot | 25-35 knot | > 35 knot |
| Gelombang | ≤ 1.0 m | 1.0-2.0 m | 2.0-3.5 m | > 3.5 m |
| Jarak Pandang | ≥ 3.0 NM | 1.0-3.0 NM | 0.5-1.0 NM | < 0.5 NM |
| Arus | ≤ 2.0 knot | 2.0-3.5 knot | 3.5-5.0 knot | > 5.0 knot |

**Keputusan yang dihasilkan (Act):**
- `AMAN_BERLAYAR` — Semua parameter dalam batas aman
- `BERLAYAR_WASPADA` — Ada parameter di zona waspada
- `TUNDA_PELAYARAN` — Ada parameter di zona bahaya
- `LARANG_BERLAYAR` — Ada parameter di zona ekstrem

**Relevansi insiden KM Putri Sakinah**: Pada saat insiden (26 Desember 2025, musim hujan), kondisi cuaca di Selat Padar diperkirakan: angin kencang, gelombang tinggi, dan arus kuat. Agent ini dirancang untuk **mendeteksi kondisi serupa dan melarang pelayaran**.

---

#### 3.4.2 🚢 Vessel Inspection Agent (`vessel_inspection_agent.py`)

**Tujuan**: Memeriksa kelayakan dan keselamatan kapal sebelum berlayar.

**Beliefs yang diamati:**
- Sertifikat kelaikan laut (valid/tidak)
- Kondisi mesin (persentase)
- Kondisi lambung (persentase)
- Jumlah & rasio life jacket
- Kelengkapan peralatan (EPIRB, radio VHF, GPS, P3K, flare)
- Kapasitas vs jumlah penumpang
- Kualifikasi crew & nakhoda
- Usia kapal

**Bobot penilaian per item:**

| Item | Bobot Risiko Jika Gagal |
|---|---|
| Sertifikat kelaikan tidak ada | +25 |
| Kondisi mesin < 50% | +20 |
| Life jacket kurang dari jumlah orang | +20 |
| Overload penumpang | +20 |
| Nakhoda tidak bersertifikat | +15 |
| Kondisi lambung < 60% | +15 |
| Crew terlatih < 50% | +10 |
| Tidak ada radio VHF | +8 |
| Tidak ada EPIRB | +5 |
| Tidak ada GPS | +5 |

**Keputusan yang dihasilkan:**
- `LAIK_LAUT` — Kapal memenuhi semua standar
- `LAIK_DENGAN_CATATAN` — Ada kekurangan minor
- `TIDAK_LAIK_LAUT` — Kapal gagal inspeksi, dilarang berlayar

---

#### 3.4.3 🗺️ Route Planning Agent (`route_planning_agent.py`)

**Tujuan**: Mengevaluasi keamanan rute dan merekomendasikan rute alternatif.

**Beliefs yang diamati:**
- Rute tujuan & apakah melewati Selat Padar
- Kondisi arus & gelombang di rute
- Posisi kapal (latitude, longitude)
- Status pasang surut

**Fitur khusus:**
- **Deteksi titik bahaya**: Menghitung jarak ke 5 titik bahaya di Selat Padar menggunakan formula Haversine
- **Rekomendasi rute alternatif**: Jika risiko Selat Padar tinggi, otomatis mencari rute lain (misalnya rute ke Pulau Rinca yang tidak melewati selat)
- **Evaluasi pasang surut**: Saat surut, arus di Selat Padar lebih kuat

**5 Titik bahaya yang dipantau:**

| Titik | Jenis | Lokasi |
|---|---|---|
| Karang Barat Padar | Karang | Sisi barat Pulau Padar |
| Zona Arus Kuat Tengah | Arus kuat | Penyempitan selat (hingga 6 knot) |
| Perairan Dangkal Timur | Perairan dangkal | Sisi timur (kedalaman < 5m) |
| Batu Karang Selatan | Karang | Tersembunyi saat surut |
| Zona Pusaran Air | Arus kuat | Terbentuk saat arus kuat |

**Keputusan yang dihasilkan:**
- `RUTE_AMAN` — Rute tidak melewati area berbahaya
- `RUTE_DITERIMA_DENGAN_CATATAN` — Ada risiko sedang
- `GANTI_RUTE` — Rute terlalu berbahaya, harus dialihkan

---

#### 3.4.4 👥 Passenger Safety Agent (`passenger_safety_agent.py`)

**Tujuan**: Memastikan keselamatan semua penumpang sebelum dan selama pelayaran.

**Beliefs yang diamati:**
- Jumlah penumpang total, asing, anak, lansia
- Status safety briefing (sudah/belum)
- Status briefing multi-bahasa
- Status pemakaian life jacket
- Manifest penumpang
- Info prosedur darurat

**Fitur khusus:**
- **Deteksi penumpang asing**: Memberikan peringatan khusus jika ada WNA yang belum mendapat briefing dalam bahasa mereka
- **Referensi insiden**: Secara eksplisit mengingatkan kasus KM Putri Sakinah dimana 4 WN Spanyol menjadi korban
- **Perlindungan kelompok rentan**: Perhatian ekstra untuk anak-anak dan lansia

**Keputusan yang dihasilkan:**
- `PENUMPANG_SIAP` — Semua persyaratan terpenuhi
- `PENUHI_PERSYARATAN_DULU` — Ada yang perlu dipenuhi
- `TUNDA_KEBERANGKATAN` — Banyak persyaratan belum dipenuhi
- `HENTIKAN_BOARDING` — Overload atau kondisi kritis

---

#### 3.4.5 🆘 Emergency Response Agent (`emergency_response_agent.py`)

**Tujuan**: Mengevaluasi kesiapan tanggap darurat kapal.

**Beliefs yang diamati:**
- Ketersediaan & uji radio VHF
- EPIRB, life raft, signal flare, P3K
- Pelatihan darurat crew
- Ketersediaan prosedur darurat
- Jarak ke pelabuhan & shelter terdekat
- Coverage sinyal komunikasi

**Fitur khusus:**
- **Emergency Plan**: Menyiapkan rencana darurat lengkap termasuk:
  - Kontak darurat (SAR Labuan Bajo, BASARNAS NTT, Polisi Air, Syahbandar, RS)
  - Titik evakuasi (Padar, Rinca, Labuan Bajo)
  - Prosedur evakuasi langkah-demi-langkah
  - Estimasi waktu respons

**Keputusan yang dihasilkan:**
- `SIAP_DARURAT` — Semua sistem darurat siap
- `PERLU_PERBAIKAN` — Ada kekurangan yang harus ditangani
- `TIDAK_SIAP_DARURAT` — Sistem darurat gagal, dilarang berlayar

---

### 3.5 `agents/orchestrator.py` — Agent Orchestrator

**Tujuan**: Mengkoordinasikan semua 5 agent dan menghasilkan keputusan akhir terintegrasi.

**Proses kerja:**
1. Menerima data environment dari skenario simulasi
2. Menjalankan ke-5 agent secara sekuensial (`run()` per agent)
3. Mengintegrasikan skor risiko dari semua agent menggunakan **weighted average** (bobot dari config)
4. Membuat keputusan akhir pelayaran
5. Mengumpulkan semua alert dan rekomendasi
6. Melakukan **analisis relevansi insiden** — membandingkan kondisi saat ini dengan insiden KM Putri Sakinah

**Formula skor total:**

```
Skor Total = Σ (Skor_Agent_i × Bobot_i) / Σ Bobot_i
```

Dimana:
- Skor_cuaca × 0.25 + Skor_kapal × 0.25 + Skor_rute × 0.20 + Skor_penumpang × 0.15 + Skor_darurat × 0.15

**Keputusan akhir:**

| Level Risiko | Keputusan | Status |
|---|---|---|
| RENDAH (≤25) | ✅ PELAYARAN DIIZINKAN | DISETUJUI |
| SEDANG (26-50) | ⚠️ PELAYARAN DIIZINKAN DENGAN SYARAT | BERSYARAT |
| TINGGI (51-75) | ⏸️ PELAYARAN HARUS DITUNDA | DITUNDA |
| KRITIS (76-100) atau ada agent kritis | 🚫 PELAYARAN DILARANG | DITOLAK |

**Catatan penting**: Jika **satu saja** agent menghasilkan keputusan kritis (misal: `LARANG_BERLAYAR`, `TIDAK_LAIK_LAUT`, dll.), maka keputusan akhir otomatis menjadi **DITOLAK** — terlepas dari skor total. Ini mengimplementasikan prinsip "**satu veto cukup untuk membatalkan**".

**Analisis Relevansi Insiden:**
Orchestrator membandingkan 5 faktor kondisi saat ini dengan kondisi insiden KM Putri Sakinah:
- Cuaca buruk (skor cuaca > 40)
- Rute melewati Selat Padar
- Ada penumpang WNA
- Kondisi kapal berisiko (skor kapal > 40)
- Kesiapan darurat kurang (skor darurat > 40)

Output berupa **skor kemiripan (0-100%)** dan daftar faktor yang serupa vs yang berhasil dicegah.

---

### 3.6 Knowledge Base

#### 3.6.1 `maritime_rules.py` — Regulasi Keselamatan

Berisi:
- **8 regulasi keselamatan maritim** (REG-001 s/d REG-008) berdasarkan peraturan Indonesia
- **Batas cuaca berlayar** — tabel threshold 4 level (aman/waspada/bahaya/ekstrem) untuk angin, gelombang, jarak pandang, dan arus
- **4 prosedur keselamatan**:
  1. Pra-keberangkatan (10 langkah)
  2. Selama pelayaran (8 langkah)
  3. Darurat kapal tenggelam (10 langkah)
  4. Darurat cuaca buruk (8 langkah)
- **Fungsi `cek_kepatuhan_regulasi()`**: Memeriksa pelanggaran kapal terhadap regulasi

#### 3.6.2 `incident_data.py` — Data Insiden

Berisi:
- **Data lengkap insiden KM Putri Sakinah**: tanggal, lokasi, korban, penyebab, faktor kontribusi, pelajaran, rekomendasi pencegahan (10 rekomendasi)
- **3 insiden historis** untuk pembelajaran pola: KM Lestari Maju, KM Sinar Bangun, KM Zahro Express
- **Fungsi `analisis_pola_insiden()`**: Menganalisis pola berulang dari semua insiden (cuaca buruk, overload, kondisi kapal)

#### 3.6.3 `padar_strait.py` — Data Selat Padar

Berisi:
- **Info geografis Selat Padar**: koordinat, lebar (0.8-2.5 NM), kedalaman, karakteristik arus
- **5 titik bahaya** dengan koordinat GPS dan radius bahaya
- **3 rute wisata populer** dari Labuan Bajo (Padar, Rinca, Komodo) dengan level kesulitan
- **Data cuaca bulanan** (12 bulan) lengkap dengan rata-rata angin, gelombang, curah hujan, dan level risiko
- **Fungsi `get_risiko_area(bulan)`**: Mendapatkan rekomendasi per bulan

---

### 3.7 Models

#### 3.7.1 `vessel.py` — Model Kapal
- **`PeralatanKeselamatan`**: Life jacket, life raft, EPIRB, radio, GPS, radar, P3K, flare + skor kelengkapan
- **`Crew`**: Nama, jabatan, sertifikasi, pengalaman, pelatihan
- **`Vessel`**: Data lengkap kapal termasuk kondisi fisik, peralatan, posisi GPS, dan metode penghitungan (usia kapal, rasio penumpang, rasio life jacket, skor kondisi)

#### 3.7.2 `weather.py` — Model Cuaca
- **`WeatherData`**: Semua parameter cuaca dan laut + metode `skor_keamanan_cuaca()` yang menghitung skor 0-100

#### 3.7.3 `risk.py` — Model Penilaian Risiko
- **`RiskFactor`**: Faktor risiko individual (nama, skor, bobot)
- **`RiskAssessment`**: Penilaian risiko terintegrasi dengan metode `hitung_skor_total()`, penentuan level otomatis, dan keputusan pelayaran
- **`EmergencyPlan`**: Rencana darurat termasuk kontak SAR, titik evakuasi, estimasi waktu respons

---

### 3.8 `utils/weather_api.py` — Integrasi Cuaca Real-Time

**Tujuan**: Mengambil data cuaca dan kondisi laut **secara real-time** dari internet untuk area Selat Padar / Labuan Bajo, sehingga sistem agent dapat menganalisis kondisi **saat ini** (bukan hanya skenario simulasi statis).

**Sumber Data**: [Open-Meteo API](https://open-meteo.com/) — API cuaca gratis, tanpa API key.

**API yang digunakan (3 endpoint):**

| No | Endpoint | Data yang Diambil | Ketersediaan |
|---|---|---|---|
| 1 | Weather Forecast API | Suhu, kelembapan, angin (kecepatan & arah), hembusan angin, tutupan awan, curah hujan, kode cuaca WMO | ✅ Selalu tersedia |
| 2 | Marine API (Gelombang) | Tinggi gelombang, arah & periode gelombang, gelombang angin, swell | ✅ Selalu tersedia |
| 3 | Marine API (Arus Laut) | Kecepatan & arah arus laut | ⚠️ Opsional (tidak semua lokasi) |

**Koordinat target:**
- Selat Padar: 8.65°S, 119.60°E
- Labuan Bajo: 8.45°S, 119.88°E

**Fungsi utama:**

| Fungsi | Kegunaan |
|---|---|
| `ambil_cuaca_realtime()` | Mengambil data dari 3 endpoint API, menggabungkan hasilnya |
| `konversi_ke_skenario()` | Mengkonversi data API menjadi format skenario yang kompatibel dengan Multi-Agent System |
| `format_laporan_cuaca()` | Memformat data menjadi laporan cuaca terstruktur dengan evaluasi status per parameter |

**Mekanisme fallback & estimasi:**
- Jika data arus laut tidak tersedia dari API, sistem **mengestimasi** arus permukaan berdasarkan kecepatan angin (arus ≈ 8% kecepatan angin di perairan sempit seperti selat)
- Jarak pandang diestimasi dari curah hujan dan tutupan awan (API cuaca tidak menyediakan visibility untuk semua lokasi)
- Kondisi laut (Sea State) otomatis ditentukan dari tinggi gelombang menggunakan Douglas Scale

**Konversi kode cuaca WMO:**
API mengembalikan kode cuaca standar WMO yang dikonversi ke kondisi sistem:

| Kode WMO | Kondisi | Deskripsi |
|---|---|---|
| 0, 1 | CERAH | Cerah ☀️ / Sebagian cerah 🌤️ |
| 2, 3 | BERAWAN | Berawan sebagian ⛅ / Mendung ☁️ |
| 51, 53, 61 | HUJAN_RINGAN | Gerimis / Hujan ringan 🌧️ |
| 55, 63, 65, 80, 81 | HUJAN_LEBAT | Hujan lebat 🌧️ |
| 95, 96, 99 | BADAI | Badai petir ⛈️ |
| 45, 48 | KABUT | Berkabut 🌫️ |

**Evaluasi cepat parameter keselamatan:**
Setiap parameter cuaca langsung dievaluasi dengan 4 level status warna:

| Parameter | 🟢 AMAN | 🟡 WASPADA | 🟠 BAHAYA | 🔴 EKSTREM |
|---|---|---|---|---|
| Angin | ≤ 15 kn | 15–25 kn | 25–35 kn | > 35 kn |
| Gelombang | ≤ 1.0 m | 1.0–2.0 m | 2.0–3.5 m | > 3.5 m |
| Arus | ≤ 2.0 kn | 2.0–3.5 kn | 3.5–5.0 kn | > 5.0 kn |
| Jarak Pandang | ≥ 3.0 NM | 1.0–3.0 NM | 0.5–1.0 NM | < 0.5 NM |

**Alur kerja fitur real-time:**
```
  Pengguna pilih [4] ──→ Fetch Weather API ──→ Fetch Marine API (gelombang)
                                                     │
                                               Fetch Marine API (arus, opsional)
                                                     │
                                                     ▼
                                          Gabungkan & estimasi data
                                                     │
                                                     ▼
                                    ┌─────────────────────────────┐
                                    │  Tampilkan Laporan Cuaca    │
                                    │  + Status per parameter     │
                                    │  + Rekomendasi cepat        │
                                    └──────────────┬──────────────┘
                                                   │
                                     Pengguna pilih "y" untuk
                                     analisis Multi-Agent penuh
                                                   │
                                                   ▼
                                    ┌─────────────────────────────┐
                                    │  Konversi ke skenario       │
                                    │  → Jalankan 5 Agent         │
                                    │  → Keputusan akhir          │
                                    └─────────────────────────────┘
```

---

### 3.9 Simulation — Skenario Simulasi

Empat skenario yang tersedia (3 statis + 1 real-time):

#### Skenario 1: Rekonstruksi KM Putri Sakinah (BERBAHAYA)
Merekonstruksi kondisi saat insiden 26 Desember 2025:
- Cuaca: Hujan lebat, angin 28 knot, gelombang 3.0m, arus 4.5 knot
- Kapal: Mesin 65%, lambung 60%, life jacket kurang, tanpa EPIRB/radar/flare
- Rute: Melewati Selat Padar saat surut
- Penumpang: 28 orang (6 WNA), tanpa safety briefing, tanpa life jacket
- Darurat: Tanpa latihan, tanpa prosedur

**Hasil yang diharapkan**: Sistem **MELARANG** pelayaran (Skor: 63.2, Level: TINGGI, Kemiripan: 85%)

#### Skenario 2: Kondisi Aman (AMAN)
Kondisi ideal untuk berlayar:
- Cuaca cerah, angin 8 knot, gelombang 0.5m
- Kapal prima, semua peralatan lengkap
- Rute aman (tidak lewat Selat Padar)
- Safety briefing multibahasa sudah dilakukan

**Hasil yang diharapkan**: Sistem **MENGIZINKAN** pelayaran (Skor: 0.9, Level: RENDAH)

#### Skenario 3: Risiko Sedang
Kondisi menengah dengan beberapa faktor risiko:
- Cuaca mendung, angin 18 knot, gelombang 1.5m
- Kapal cukup baik tapi ada kekurangan peralatan
- Rute melewati Selat Padar tapi arus masih sedang

**Hasil yang diharapkan**: Sistem **MENGIZINKAN DENGAN SYARAT**

#### Skenario 4: Cuaca Real-Time (LIVE)
Mengambil data cuaca **langsung dari internet** menggunakan Open-Meteo API:
- Cuaca: Data LIVE dari Weather Forecast API + Marine API
- Kapal: Template kapal wisata standar (memenuhi standar)
- Rute: Melewati Selat Padar ke Pulau Padar
- Penumpang: 25 orang (8 WNA), semua prosedur terpenuhi

**Hasil**: Bervariasi tergantung kondisi cuaca saat dijalankan. Faktor cuaca menjadi **penentu utama** karena komponen lain (kapal, penumpang, darurat) menggunakan template standar yang layak.

---

### 3.10 `main.py` — Antarmuka Pengguna

Menyediakan antarmuka terminal interaktif dengan library **Rich** untuk:
- Header sistem dan informasi insiden referensi
- Menu pilihan skenario (termasuk analisis cuaca real-time)
- Animasi proses saat agent berjalan
- Tampilan hasil berformat tabel, tree, dan panel berwarna
- **Laporan cuaca real-time** dengan status berwarna per parameter
- Tabel skor per agent
- Daftar alert dan rekomendasi terstruktur
- Analisis relevansi insiden
- Fallback ke plain-text jika Rich tidak terinstall

---

## 4. CARA MENJALANKAN SISTEM

### 4.1 Prasyarat
- Python 3.9 atau lebih baru
- Library `rich` (opsional, untuk UI terminal)

### 4.2 Instalasi
```bash
cd ai/
pip install -r requirements.txt
```

### 4.3 Menjalankan
```bash
python main.py
```

### 4.4 Menu Interaktif
Setelah dijalankan, pengguna akan melihat:
1. Header sistem dan info insiden KM Putri Sakinah
2. Menu pilihan:
   - `[1]` Jalankan simulasi rekonstruksi KM Putri Sakinah
   - `[2]` Jalankan simulasi kondisi aman
   - `[3]` Jalankan simulasi risiko sedang
   - `[4]` 📡 **Analisis Cuaca Real-Time Labuan Bajo (LIVE)** — Memerlukan koneksi internet
   - `[5]` Lihat analisis pola insiden historis
   - `[6]` Lihat prosedur keselamatan standar
   - `[0]` Keluar

---

## 5. ALUR OPERASIONAL SISTEM

```
PENGGUNA                         SISTEM MSIAS
────────                         ─────────────
 Pilih skenario ──────────────→  Load data skenario
                                      │
                                      ▼
                                 ┌─────────────────────────┐
                                 │  Orchestrator memulai    │
                                 │  ke-5 agent              │
                                 └──────────┬──────────────┘
                                            │
                          ┌─────────────────┼─────────────────┐
                          │                 │                 │
                    ┌─────▼─────┐    ┌─────▼─────┐    ┌─────▼─────┐
                    │  Weather  │    │  Vessel   │    │  Route    │  ...
                    │  Agent    │    │  Agent    │    │  Agent    │
                    │           │    │           │    │           │
                    │ Perceive  │    │ Perceive  │    │ Perceive  │
                    │ Deliberate│    │ Deliberate│    │ Deliberate│
                    │ Act       │    │ Act       │    │ Act       │
                    │           │    │           │    │           │
                    │ Skor: 63  │    │ Skor: 56  │    │ Skor: 73  │
                    └─────┬─────┘    └─────┬─────┘    └─────┬─────┘
                          │                │                │
                          └────────────────┼────────────────┘
                                           │
                                    ┌──────▼──────┐
                                    │ Integrasi   │
                                    │ Weighted    │
                                    │ Average     │
                                    │             │
                                    │ Skor: 63.2  │
                                    │ Level:TINGGI│
                                    └──────┬──────┘
                                           │
                                    ┌──────▼──────────┐
                                    │ Keputusan Akhir  │
                                    │ 🚫 DILARANG     │
                                    │                  │
                                    │ + Alerts (23)    │
                                    │ + Rekomendasi    │
                                    │ + Relevansi 85%  │
                                    └──────┬───────────┘
                                           │
 Lihat hasil ◄────────────────────  Tampilkan di terminal
```

---

## 6. PENDEKATAN AI YANG DIGUNAKAN

### 6.1 Kategori AI
Sistem ini termasuk **AI Simbolik (Symbolic AI)** / **AI Klasik**, bukan Machine Learning. Pendekatan yang digunakan:

| Teknik AI | Implementasi |
|---|---|
| **Multi-Agent System** | 5 agent otonom + 1 orchestrator yang berkoordinasi |
| **BDI Architecture** | Setiap agent memiliki Belief, Desire, Intention |
| **Knowledge-Based System** | Basis pengetahuan regulasi, insiden, dan geografi |
| **Rule-Based Reasoning** | Aturan if-then untuk evaluasi risiko per parameter |
| **Weighted Scoring** | Skor risiko berbobot untuk keputusan terintegrasi |
| **Case-Based Reasoning** | Membandingkan kondisi saat ini dengan kasus historis |

### 6.2 Mengapa Multi-Agent?
- **Modularitas**: Setiap aspek keselamatan ditangani oleh agent spesialis
- **Scalability**: Mudah menambah agent baru (misal: Traffic Agent, Cargo Agent)
- **Robustness**: Jika satu agent gagal, agent lain tetap berjalan
- **Transparency**: Keputusan dapat dilacak per agent

### 6.3 Mengapa BDI?
- **Kognitif**: Memodelkan proses pengambilan keputusan seperti manusia
- **Reaktif & Proaktif**: Agent bereaksi terhadap perubahan lingkungan sekaligus memiliki tujuan jangka panjang
- **Explainable**: Proses keputusan transparan (beliefs → desires → intentions → action)

---

## 7. HASIL VALIDASI

### 7.1 Skenario 1: KM Putri Sakinah (Harus DITOLAK)

| Agent | Skor | Level | Keputusan |
|---|---|---|---|
| Weather | 63 | TINGGI | TUNDA_PELAYARAN |
| Vessel | 56 | TINGGI | TIDAK_LAIK_LAUT |
| Route | 73 | TINGGI | GANTI_RUTE |
| Passenger | 71 | TINGGI | TUNDA_KEBERANGKATAN |
| Emergency | 55 | TINGGI | TIDAK_SIAP_DARURAT |
| **TOTAL** | **63.2** | **TINGGI** | **🚫 DILARANG** |

- **23 alert** terdeteksi
- **Kemiripan dengan insiden asli: 85%**
- ✅ Sistem berhasil **mencegah** pelayaran

### 7.2 Skenario 2: Kondisi Aman (Harus DISETUJUI)

| Agent | Skor | Level | Keputusan |
|---|---|---|---|
| Weather | 0 | RENDAH | AMAN_BERLAYAR |
| Vessel | 0 | RENDAH | LAIK_LAUT |
| Route | 0 | RENDAH | RUTE_AMAN |
| Passenger | 0 | RENDAH | PENUMPANG_SIAP |
| Emergency | 5 | RENDAH | SIAP_DARURAT |
| **TOTAL** | **0.9** | **RENDAH** | **✅ DIIZINKAN** |

- ✅ Sistem mengizinkan pelayaran yang aman

---

## 8. KESIMPULAN

Sistem **MSIAS** berhasil mendemonstrasikan bahwa Intelligent Agent berbasis Multi-Agent BDI dapat:

1. **Mendeteksi** semua faktor risiko yang berkontribusi pada insiden KM Putri Sakinah
2. **Mencegah** pelayaran dalam kondisi yang merekonstruksi insiden tersebut (skor kemiripan 85%)
3. **Membedakan** antara kondisi bahaya dan kondisi aman secara akurat
4. **Memberikan rekomendasi** konkret dan terstruktur untuk setiap aspek keselamatan
5. **Mengkoordinasikan** 5 agent spesialis menjadi satu keputusan terintegrasi
6. **Menganalisis cuaca real-time** — mengambil data cuaca dan laut terkini dari Open-Meteo API dan langsung mengevaluasinya menggunakan ke-5 agent untuk memberikan rekomendasi keselamatan berbasis kondisi aktual

Dengan fitur **analisis cuaca real-time**, sistem tidak lagi hanya bergantung pada skenario simulasi statis, melainkan dapat digunakan kapan saja untuk mengecek apakah kondisi cuaca di Selat Padar / Labuan Bajo saat ini aman untuk berlayar.

Jika sistem seperti ini diimplementasikan dan dioperasikan pada 26 Desember 2025, **pelayaran KM Putri Sakinah akan dicegah** dan 4 nyawa WN Spanyol berpotensi diselamatkan.
