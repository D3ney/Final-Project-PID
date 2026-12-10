import os
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT_DIR / "pdf-arsitektur"
PDF_PATH = PDF_DIR / "Penjelasan_Arsitektur_dan_Implementasi_PID_Kelompok6.pdf"

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>Penjelasan Arsitektur &amp; Implementasi PID Kelompok 6</title>
<style>
  @page {
    size: A4;
    margin: 15mm 14mm 17mm 14mm;
  }

  * {
    box-sizing: border-box;
  }

  body {
    margin: 0;
    padding: 0;
    background: #FFFFFF;
    color: #1E293B;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 9.2pt;
    line-height: 1.48;
  }

  .hero {
    background: #0B0F14;
    color: #FFFFFF;
    border-left: 5px solid #00BCD4;
    border-radius: 6px;
    padding: 15px 18px;
    margin-bottom: 12px;
  }

  .hero-kicker {
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8pt;
    letter-spacing: 0.08em;
    color: #00BCD4;
    text-transform: uppercase;
    margin-bottom: 4px;
    font-weight: 700;
  }

  .hero h1 {
    margin: 0 0 5px 0;
    font-size: 16pt;
    line-height: 1.25;
    color: #FFFFFF;
  }

  .hero p {
    margin: 0;
    font-size: 8.8pt;
    color: #CBD5E1;
  }

  .kpi-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 12px;
    break-inside: avoid;
  }

  .kpi-card {
    background: #F8FAFC;
    border: 1px solid #DCE3EA;
    border-top: 3px solid #00BCD4;
    border-radius: 5px;
    padding: 7px 9px;
  }

  .kpi-label {
    font-size: 7.3pt;
    color: #475569;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 0.04em;
  }

  .kpi-val {
    font-size: 9.8pt;
    font-weight: 700;
    color: #0F172A;
    margin-top: 2px;
  }

  h2 {
    font-size: 11.6pt;
    color: #0B0F14;
    border-bottom: 2px solid #00BCD4;
    padding-bottom: 4px;
    margin: 14px 0 8px 0;
    break-after: avoid;
  }

  h3 {
    font-size: 9.8pt;
    color: #0F172A;
    margin: 9px 0 4px 0;
    break-after: avoid;
  }

  p {
    margin: 0 0 6px 0;
  }

  ul, ol {
    margin: 0 0 7px 0;
    padding-left: 18px;
  }

  li {
    margin-bottom: 3px;
  }

  code {
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.2pt;
    background: #F1F5F9;
    color: #0F172A;
    padding: 1px 4px;
    border-radius: 3px;
  }

  table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 10px 0;
    font-size: 8.2pt;
    break-inside: avoid;
  }

  th {
    background: #0B0F14;
    color: #FFFFFF;
    text-align: left;
    padding: 5px 7px;
    border: 1px solid #1E293B;
    font-weight: 600;
  }

  th code {
    background: #1E293B;
    color: #00BCD4;
  }

  td {
    padding: 5px 7px;
    border: 1px solid #DCE3EA;
    vertical-align: top;
  }

  tr:nth-child(even) td {
    background: #F8FAFC;
  }

  .callout {
    background: #F0FDFA;
    border: 1px solid #99F6E4;
    border-left: 4px solid #00BCD4;
    border-radius: 5px;
    padding: 8px 10px;
    margin: 7px 0 9px 0;
    font-size: 8.5pt;
    break-inside: avoid;
  }

  .diagram-box {
    background: #0B0F14;
    border: 1px solid #1E293B;
    border-radius: 6px;
    padding: 10px;
    margin: 7px 0 10px 0;
    break-inside: avoid;
  }

  .two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin: 6px 0 9px 0;
    break-inside: avoid;
  }

  .panel {
    background: #F8FAFC;
    border: 1px solid #DCE3EA;
    border-radius: 5px;
    padding: 8px 10px;
  }

  .panel h4 {
    margin: 0 0 4px 0;
    font-size: 9.2pt;
    color: #0B0F14;
    border-left: 3px solid #00BCD4;
    padding-left: 6px;
  }

  .qa-item {
    background: #F8FAFC;
    border: 1px solid #DCE3EA;
    border-left: 3px solid #00BCD4;
    border-radius: 5px;
    padding: 7px 10px;
    margin-bottom: 6px;
    break-inside: avoid;
  }

  .qa-q {
    font-weight: 700;
    color: #0B0F14;
    margin-bottom: 2px;
  }

  .qa-a {
    color: #334155;
    font-size: 8.6pt;
  }

  .page-break {
    break-before: page;
  }

  .footer-note {
    margin-top: 10px;
    padding-top: 6px;
    border-top: 1px solid #DCE3EA;
    font-size: 7.8pt;
    color: #64748B;
    text-align: center;
  }
</style>
</head>
<body>

  <div class="hero">
    <div class="hero-kicker">FINAL PROJECT PID | KELOMPOK 6 | TECHNICAL ARCHITECTURE &amp; STUDY BRIEF</div>
    <h1>Penjelasan Pekerjaan, Arsitektur Sistem, &amp; Bekal Tanya Jawab</h1>
    <p>Ringkasan lengkap apa saja yang telah dibangun di <code>pid-weather-pipeline</code>, rancangan arsitektur end-to-end, kesinambungan dari Case Based 01, hasil uji terverifikasi, serta panduan persiapan presentasi Kelompok 6.</p>
  </div>

  <div class="kpi-row">
    <div class="kpi-card">
      <div class="kpi-label">Kepatuhan Rubrik</div>
      <div class="kpi-val">4A-4H + Uji 6 Aspek</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">Model Penyimpanan</div>
      <div class="kpi-val">4 Schema (15 Tabel)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">Throughput MQTT</div>
      <div class="kpi-val">370.93 msg/s (100/100)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-label">Footprint Docker</div>
      <div class="kpi-val">~505 MiB (8 Layanan)</div>
    </div>
  </div>

  <h2>Bagian 1: Apa Saja yang Sudah Dikerjakan &amp; Peta Ketentuan Tugas</h2>
  <p>Proyek akhir ini mentransformasikan rancangan konseptual pada <strong>Case Based 01</strong> (validasi V1-V5, integritas I1-I4, karantina tanpa hapus data, outlier O1/O2, logging dan audit trail, incremental high-watermark, normalisasi zona waktu UTC ke WIB, dan idempotency) menjadi sistem pipeline nyata berbasis <strong>External Public API (Open-Meteo Weather &amp; Air Quality)</strong> untuk 4 kota Indonesia (5 stasiun: Malang Pusat, Malang Utara/UB, Jakarta, Medan, Surabaya).</p>

  <table>
    <thead>
      <tr>
        <th>Ketentuan PID (Bobot)</th>
        <th>Implementasi Nyata yang Dibangun</th>
        <th>Kesinambungan dari Case Based 01</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>4A. Data Acquisition</strong> (bag. 10%)</td>
        <td>Batch HTTP tarik Open-Meteo Forecast + Air Quality (<code>httpx</code>) dan Stream MQTT Producer ke Mosquitto QoS 1.</td>
        <td>Mengganti hardware ESP32 fisik dengan sumber API eksternal + stream simulator sesuai Ketentuan hlm. 2.</td>
      </tr>
      <tr>
        <td><strong>4B. Data Modeling</strong> (bag. 10%)</td>
        <td>PostgreSQL 16 terpisah menjadi 4 schema (<code>raw</code>, <code>clean</code>, <code>analytics</code>, <code>audit</code>) dengan 15 tabel dan metadata kota/stasiun.</td>
        <td>Memperluas skema <code>rooms</code>/<code>devices</code> menjadi <code>clean.cities</code> dan <code>clean.stations</code> (2 stasiun di Malang).</td>
      </tr>
      <tr>
        <td><strong>4C. ETL &amp; Data Quality</strong> (bag. 20%)</td>
        <td>Shared validator Python: V1-V5, T1-T6 (UTC ke WIB), deduplikasi <code>event_id</code>, karantina, O1/O2, cek I4, Before vs After.</td>
        <td>Mengimplementasikan penuh seluruh aturan validasi, kode penolakan, dan audit trail Kelompok 6.</td>
      </tr>
      <tr>
        <td><strong>4D. Batch &amp; Stream</strong> (bag. 20%)</td>
        <td>Batch: agregasi harian multi-kota + rekonsiliasi. Stream: filter real-time, Tumbling Window 1-menit, DLQ, early warning.</td>
        <td>Menjawab kebutuhan pemisahan bounded batch vs unbounded stream pada proyek akhir.</td>
      </tr>
      <tr>
        <td><strong>4E. Orchestration</strong> (bag. 10%)</td>
        <td>Prefect 3 Server + Worker berjadwal 300s, DAG 5 task, 3x retry + backoff, hook <code>on_failure</code> ke <code>audit.alerts</code>.</td>
        <td>Mengembangkan eksekusi Prefect lokal dari progres awal menjadi deployment tercontainerisasi penuh.</td>
      </tr>
      <tr>
        <td><strong>4F. Serving &amp; UI</strong> (5%)</td>
        <td>FastAPI REST API (8 endpoint + Swagger gelap-cyan) dan Streamlit Dashboard 4 tab bertema gelap-cyan <code>JetBrains Mono</code>.</td>
        <td>Mewujudkan mockup laporan rata-rata suhu menjadi dashboard live dan REST API terproteksi.</td>
      </tr>
      <tr>
        <td><strong>4G. Deployment</strong> (bag. 10%)</td>
        <td>Docker Compose 8 service pada bridge network <code>pid_net</code>, healthcheck, <code>.env.example</code>, dan blueprint migrasi cloud.</td>
        <td>Memastikan sistem portabel dan reproducible di semua laptop anggota kelompok &amp; dosen.</td>
      </tr>
      <tr>
        <td><strong>4H &amp; Sec. Monitoring</strong> (10%)</td>
        <td>Keamanan 4 lapis, structured JSON logging, <code>audit.row_audit_trail</code>, metrik CPU/RAM/latency/throughput, alert panel.</td>
        <td>Mewujudkan subbab 6.2 (Logging &amp; Audit Trail) dan menghapus celah kredensial plaintext.</td>
      </tr>
      <tr>
        <td><strong>Bagian 5. Pengujian</strong> (10%)</td>
        <td>4 skrip uji otomatis (Security, Data Quality, Failure Handling, Performance) + panduan demo 9 poin di <code>DEMO_GUIDE.md</code>.</td>
        <td>Mengotomatiskan skenario uji 9 baris Case Based 01 menjadi uji sistem end-to-end berulang.</td>
      </tr>
    </tbody>
  </table>

  <h2>Bagian 2: Penjelasan Arsitektur End-to-End</h2>
  <div class="diagram-box">
    <svg viewBox="0 0 760 315" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram Arsitektur End-to-End Weather dan AQI Pipeline">
      <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#00BCD4"/>
        </marker>
      </defs>
      <rect x="0" y="0" width="760" height="315" fill="#0B0F14" rx="6"/>

      <!-- Source -->
      <rect x="220" y="12" width="320" height="44" fill="#1A1A1A" stroke="#00BCD4" stroke-width="1.5" rx="6"/>
      <text x="380" y="30" fill="#00BCD4" font-size="10" font-family="Consolas, monospace" font-weight="bold" text-anchor="middle">EXTERNAL PUBLIC API: OPEN-METEO</text>
      <text x="380" y="45" fill="#E0E0E0" font-size="9" font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">Weather API (Temp, RH, Wind) + Air Quality API (PM2.5, PM10, US AQI)</text>

      <!-- Arrows from Source -->
      <line x1="290" y1="56" x2="175" y2="82" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>
      <line x1="470" y1="56" x2="585" y2="82" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>

      <!-- Batch Branch -->
      <rect x="20" y="86" width="335" height="92" fill="#1A1A1A" stroke="#334155" stroke-width="1.2" rx="6"/>
      <text x="34" y="103" fill="#00BCD4" font-size="9.5" font-family="Consolas, monospace" font-weight="bold">JALUR BATCH (PREFECT 3 | TIAP 300s)</text>
      <text x="34" y="119" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">1. Extract Open-Meteo + High-Watermark (since - 1 jam)</text>
      <text x="34" y="133" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">2. Stage JSONB ke raw.weather_events | 3x Retry + Backoff</text>
      <text x="34" y="147" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">3. Validasi V1-V5, Dedup/Idempotency, Join, Outlier O1/O2</text>
      <text x="34" y="161" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">4. Cek Konsistensi I4 -&gt; Atomic Commit &amp; Batch Daily Summary</text>

      <!-- Stream Branch -->
      <rect x="405" y="86" width="335" height="92" fill="#1A1A1A" stroke="#334155" stroke-width="1.2" rx="6"/>
      <text x="419" y="103" fill="#00BCD4" font-size="9.5" font-family="Consolas, monospace" font-weight="bold">JALUR STREAMING (MQTT | TIAP 5s)</text>
      <text x="419" y="119" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">1. Stream Producer -&gt; Eclipse Mosquitto (QoS 1 + Auth)</text>
      <text x="419" y="133" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">2. Python Consumer: Parse JSON + Validasi Real-Time</text>
      <text x="419" y="147" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">3. Payload Rusak -&gt; Topic weather/dlq &amp; clean.quarantine</text>
      <text x="419" y="161" fill="#FFFFFF" font-size="8.8" font-family="Segoe UI, Arial, sans-serif">4. Tumbling Window 1-Menit &amp; Early-Warning Alert (AQI/Temp)</text>

      <!-- Arrows to Storage -->
      <line x1="187" y1="178" x2="290" y2="202" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>
      <line x1="572" y1="178" x2="470" y2="202" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>

      <!-- Storage -->
      <rect x="95" y="206" width="570" height="44" fill="#1A1A1A" stroke="#00BCD4" stroke-width="1.5" rx="6"/>
      <text x="380" y="224" fill="#FFFFFF" font-size="9.8" font-family="Consolas, monospace" font-weight="bold" text-anchor="middle">POSTGRESQL 16 (4 SCHEMA | ROLE: etl_writer vs api_readonly)</text>
      <text x="380" y="239" fill="#CBD5E1" font-size="8.6" font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">raw (staging) | clean (valid, quarantine, dup, metadata) | analytics (daily, window_1m, before_after) | audit (runs, logs, alerts, watermarks)</text>

      <!-- Arrows to Serving -->
      <line x1="280" y1="250" x2="200" y2="269" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>
      <line x1="480" y1="250" x2="560" y2="269" stroke="#00BCD4" stroke-width="1.5" marker-end="url(#arrow)"/>

      <!-- Serving -->
      <rect x="40" y="272" width="320" height="34" fill="#1A1A1A" stroke="#334155" stroke-width="1.2" rx="5"/>
      <text x="200" y="293" fill="#00BCD4" font-size="9.2" font-family="Consolas, monospace" font-weight="bold" text-anchor="middle">FASTAPI REST API (:8000) | X-API-Key 401/403</text>

      <rect x="400" y="272" width="320" height="34" fill="#1A1A1A" stroke="#334155" stroke-width="1.2" rx="5"/>
      <text x="560" y="293" fill="#00BCD4" font-size="9.2" font-family="Consolas, monospace" font-weight="bold" text-anchor="middle">STREAMLIT DASHBOARD (:8501) | 4 Tab + Prefect Panel</text>
    </svg>
  </div>

  <div class="two-col">
    <div class="panel">
      <h4>Mengapa Batch Processing Dibutuhkan?</h4>
      <p>Menangani data historis terikat waktu (<em>bounded data</em>) per jam untuk analitik tren harian antar kota (<code>analytics.batch_daily_summary</code>), rekonsiliasi penuh dengan <em>high-watermark</em>, serta perhitungan dampak pembersihan <em>Before vs After</em>.</p>
    </div>
    <div class="panel">
      <h4>Mengapa Stream Processing Dibutuhkan?</h4>
      <p>Menangani aliran kejadian kontinu (<em>unbounded data</em>) tiap 5 detik melalui MQTT untuk pemantauan nyaris seketika, agregasi <em>Tumbling Window 1-menit</em> (<code>analytics.stream_window_1m</code>), routing payload rusak ke <code>weather/dlq</code>, dan alert dini.</p>
    </div>
  </div>

  <h2>Bagian 3: Model Data PostgreSQL &amp; Alasan Pemilihan Teknologi</h2>
  <h3>3.1 Pemisahan 4 Schema &amp; 15 Tabel PostgreSQL 16</h3>
  <table>
    <thead>
      <tr>
        <th>Schema</th>
        <th>Daftar Tabel / Objek</th>
        <th>Fungsi Arsitektural</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>raw</code></td>
        <td><code>weather_events</code> (1 tabel)</td>
        <td>Menyimpan seluruh data mentah apa adanya beserta <code>raw_payload JSONB</code> agar dapat ditelusuri ulang tanpa mengubah sumber asli. Terlarang diakses oleh <code>api_readonly</code>.</td>
      </tr>
      <tr>
        <td><code>clean</code></td>
        <td><code>cities</code>, <code>stations</code>, <code>weather_readings</code>, <code>quarantine</code>, <code>duplicate_log</code> (5 tabel)</td>
        <td>Menyimpan metadata 4 kota &amp; 5 stasiun, pembacaan valid ber-PK <code>event_id</code> (idempotency), data cacat yang dikarantina tanpa dihapus, serta log duplikat &amp; konflik nilai.</td>
      </tr>
      <tr>
        <td><code>analytics</code></td>
        <td><code>batch_daily_summary</code>, <code>stream_window_1m</code>, <code>before_after_summary</code> (3 tabel)</td>
        <td>Lapisan siap saji untuk FastAPI &amp; Dashboard: ringkasan harian WIB, agregasi tumbling window 1-menit, dan perbandingan rata-rata suhu mentah vs bersih.</td>
      </tr>
      <tr>
        <td><code>audit</code></td>
        <td><code>watermarks</code>, <code>pipeline_runs</code>, <code>event_logs</code>, <code>row_audit_trail</code>, <code>alerts</code>, <code>system_metrics</code> + fungsi <code>acknowledge_alert()</code> (6 tabel)</td>
        <td>Menyimpan penanda incremental load per stasiun, ringkasan eksekusi &amp; cek I4, log terstruktur, audit trail nasib setiap baris, notifikasi alert, dan metrik CPU/RAM/latency/throughput.</td>
      </tr>
    </tbody>
  </table>

  <div class="page-break"></div>

  <h3>3.2 Justifikasi Teknis Pemilihan Teknologi (Mengapa Bukan Spark/Airflow/Kafka?)</h3>
  <table>
    <thead>
      <tr>
        <th>Komponen</th>
        <th>Teknologi Dipilih</th>
        <th>Alasan Teknis &amp; Kesesuaian Resource</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Sumber Data</td>
        <td>Open-Meteo Public API</td>
        <td>Gratis tanpa API key, bebas blokir ISP, menyediakan data cuaca + kualitas udara nyata sekaligus, dan menghilangkan risiko kegagalan hardware ESP32 saat demo daring.</td>
      </tr>
      <tr>
        <td>Message Broker</td>
        <td>Eclipse Mosquitto (MQTT)</td>
        <td>Hanya memakai ~3 MiB RAM di container (vs Kafka JVM ~500+ MiB), mendukung autentikasi username/password, QoS 1, dan topik Dead Letter Queue (<code>weather/dlq</code>).</td>
      </tr>
      <tr>
        <td>Stream Processor</td>
        <td>Python Stream Consumer</td>
        <td>~22 MiB RAM, mudah dibaca oleh 5 anggota kelompok, dan mampu menampung burst 100 pesan dalam 0.27 detik (370.93 msg/s) sambil menjalankan validasi dan tumbling window 1-menit.</td>
      </tr>
      <tr>
        <td>Orchestrator</td>
        <td>Prefect 3 Server + Worker</td>
        <td>UI modern di port <code>:4200</code>, mendukung retry backoff &amp; hook <code>on_failure</code>, jauh lebih ringan (~280 MiB total) dibanding Apache Airflow (~2-3 GB RAM) di laptop 8-12 GB saat Zoom aktif.</td>
      </tr>
      <tr>
        <td>Storage</td>
        <td>PostgreSQL 16 (Multi-Schema)</td>
        <td>Mendukung relasi metadata, indeks time-series, JSONB untuk raw payload, transaksi atomik ACID, dan pemisahan role least-privilege dalam satu mesin (~62 MiB RAM).</td>
      </tr>
      <tr>
        <td>Serving &amp; UI</td>
        <td>FastAPI + Streamlit</td>
        <td>FastAPI memberi REST API ber-OpenAPI docs + API Key auth, sedangkan Streamlit menyajikan 4 tab visualisasi interaktif + metrik monitoring tanpa perlu container Prometheus/Grafana terpisah.</td>
      </tr>
    </tbody>
  </table>

  <h2>Bagian 4: Logika Inti Data Quality, Outlier, Watermark, &amp; Idempotency</h2>
  <ul>
    <li><strong>Normalisasi Timestamp (T1-T6) &amp; Deterministik <code>event_id</code>:</strong> Observasi Open-Meteo mengembalikan format <code>YYYY-MM-DDTHH:MM</code> tanpa penanda zona. Saat mode API batch (<code>assume_open_meteo_utc=True</code>), validator menambahkan zona UTC dan memotong presisi ke detik; untuk input lain tanpa zona (T2), tahun &lt; 2020 (T5), atau &gt; 1 jam di masa depan (T6), record langsung ditolak sebagai <code>INVALID_FORMAT</code>. Tampilan dashboard dan laporan mengonversi waktu ke WIB (<code>Asia/Jakarta</code> / +07:00). Karena Open-Meteo tidak mengirim ID unik, sistem membentuk <code>event_id</code> deterministik: <code>{station_id}_{YYYYMMDDTHHMMSSZ}_{source_mode}</code>.</li>
    <li><strong>Aturan Validasi &amp; Integritas (V1-V5 &amp; I1-I4):</strong> Suhu wajib numerik dan berada di rentang <code>-10.0</code> sampai <code>60.0 C</code> (<code>INVALID_TEMP</code>); kelembapan <code>0-100%</code>; PM2.5/PM10 tidak negatif dan US AQI di <code>0-500</code> (<code>INVALID_AQI</code>); <code>station_id</code> harus terdaftar di <code>clean.stations</code> (I2: <code>UNKNOWN_STATION</code>). Setiap run batch memverifikasi konsistensi I4: <code>valid + rejected + duplicate == total_received</code>.</li>
    <li><strong>Deteksi Outlier Kontekstual (O1 &amp; O2):</strong> Berbeda dengan validasi yang mengkarantina data, outlier tetap disimpan dan dihitung namun diberi tanda <code>is_suspect_outlier = TRUE</code> agar dapat ditinjau operator:
      <ul>
        <li><code>O1_SPIKE</code>: selisih suhu berturut-turut pada stasiun yang sama &gt; <code>2.5 C</code> dalam selang waktu &lt;= <code>600 detik</code>.</li>
        <li><code>O2_CITY_DEVIATION</code>: selisih suhu suatu stasiun &gt; <code>5.0 C</code> terhadap median stasiun lain di kota yang sama pada bucket 5 menit yang sama (diuji nyata pada 2 stasiun Kota Malang: <code>ST-MLG-01</code> dan <code>ST-MLG-02</code>).</li>
      </ul>
    </li>
    <li><strong>Incremental Load &amp; Transaksi Atomik (Idempotency):</strong> Batch extractor membaca <code>audit.watermarks</code> dan mengambil data sejak <code>last_watermark - 1 jam</code> untuk menangkap data terlambat; overlap disaring aman melalui PK <code>event_id</code> (<code>ON CONFLICT DO NOTHING</code>) serta dicatat di <code>clean.duplicate_log</code>. Seluruh penulisan <code>weather_readings</code>, <code>quarantine</code>, <code>duplicate_log</code>, <code>row_audit_trail</code>, dan pembaruan <code>watermarks</code> berjalan dalam satu transaksi ACID: jika gagal atau cek I4 tidak cocok, seluruh transaksi di-rollback dan watermark tidak maju.</li>
  </ul>

  <div class="page-break"></div>

  <h2>Bagian 5: Keamanan 4 Lapis, Monitoring/Logging, &amp; Desain UI</h2>
  <div class="two-col">
    <div class="panel">
      <h4>Arsitektur Keamanan 4 Lapis</h4>
      <ul>
        <li><strong>Lapis 1 (Secret Management):</strong> Kredensial disimpan di <code>.env</code> yang di-gitignore; tidak ada password atau API key hardcode di source code.</li>
        <li><strong>Lapis 2 (Database Least-Privilege):</strong> <code>etl_writer</code> memiliki hak tulis pipeline, sedangkan <code>api_readonly</code> hanya boleh <code>SELECT</code> pada <code>clean</code>, <code>analytics</code>, <code>audit</code> (terlarang membaca <code>raw</code> dan melakukan <code>INSERT/UPDATE/DELETE</code>). Aksi ack alert memakai fungsi <code>SECURITY DEFINER</code> sempit (<code>audit.acknowledge_alert</code>).</li>
        <li><strong>Lapis 3 (MQTT Auth):</strong> Mosquitto mematikan akses anonim (<code>allow_anonymous false</code>) dan menggenerate file password saat startup container.</li>
        <li><strong>Lapis 4 (API Key RBAC):</strong> FastAPI memeriksa header <code>X-API-Key</code> (401 jika kosong/salah, 403 jika key reader memanggil endpoint admin <code>/ack</code>).</li>
      </ul>
    </div>
    <div class="panel">
      <h4>Monitoring, Logging, &amp; Desain UI</h4>
      <ul>
        <li><strong>Structured Logging:</strong> Setiap worker menulis log JSON ke stdout sekaligus ke <code>audit.event_logs</code> (level INFO/WARNING/ERROR, <code>run_id</code>, <code>step</code>, <code>http_status</code>, <code>retry_count</code>).</li>
        <li><strong>Resource &amp; Latency Metrics:</strong> <code>psutil</code> dan stopwatch mencatat CPU%, memory MB, latency ms, dan throughput ke <code>audit.system_metrics</code>.</li>
        <li><strong>Desain UI Gelap-Cyan:</strong> Streamlit (<code>:8501</code>) dan FastAPI Swagger (<code>:8000/docs</code>) memakai tema datar <code>#000000</code>/<code>#1A1A1A</code>, aksen <code>#00BCD4</code> (teks <code>#000000</code> kontras <code>9.14:1</code>), tipografi <code>JetBrains Mono</code>, fokus keyboard 2px, target sentuh 44px, tanpa emoji dan tanpa mem-patch SPA Prefect <code>:4200</code> (ringkasan Prefect ditarik lewat REST API ke Tab 4).</li>
      </ul>
    </div>
  </div>

  <h2>Bagian 6: Ringkasan Bukti Pengujian Aktual &amp; Skalabilitas Cloud</h2>
  <table>
    <thead>
      <tr>
        <th>Aspek Pengujian</th>
        <th>Skrip / Metode Uji</th>
        <th>Hasil Aktual Terverifikasi di Sistem</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Functional &amp; Integration</td>
        <td>Batch startup + Stream MQTT</td>
        <td>Batch awal menarik 380 baris dari 5 stasiun dalam 5.05s (I4=OK); stream MQTT mengalir tiap 5s mengisi Tumbling Window 1-menit di 4 kota.</td>
      </tr>
      <tr>
        <td>Data Quality Testing</td>
        <td><code>scripts.inject_dq_test</code></td>
        <td>Karantina menangkap <code>INVALID_TEMP</code> (4), <code>UNKNOWN_STATION</code> (2), <code>INVALID_AQI</code> (1), <code>INVALID_FORMAT</code> (1), <code>MALFORMED_JSON</code> (1 ke DLQ); outlier O1 (2) &amp; O2 (2) tertandai; rata-rata Malang Before <code>34.02 C</code> terkoreksi menjadi After <code>25.83 C</code>.</td>
      </tr>
      <tr>
        <td>Security Testing</td>
        <td><code>scripts.test_security</code></td>
        <td>FastAPI 401/403/200 lulus; Mosquitto menolak koneksi tak terautentikasi; PostgreSQL <code>api_readonly</code> ditolak akses <code>raw.*</code> dan <code>INSERT</code>.</td>
      </tr>
      <tr>
        <td>Failure Handling</td>
        <td><code>scripts.test_failure_batch</code> + stop/start Mosquitto</td>
        <td>Batch API unreachable melakukan 3x retry, gagal aman sebagai <code>FAILED_API</code>, watermark tidak berubah, dan alert <code>CRITICAL</code> tercatat; consumer MQTT auto-reconnect.</td>
      </tr>
      <tr>
        <td>Performance Testing</td>
        <td><code>scripts.test_performance</code> + <code>docker stats</code></td>
        <td>FastAPI <code>p50 = 11.58 ms</code>, <code>p95 = 18.83 ms</code>; burst 100 pesan MQTT tersimpan 100/100 dalam <code>0.27 s</code> (<code>370.93 msg/s</code>); total RAM 8 container hanya ~505 MiB.</td>
      </tr>
    </tbody>
  </table>

  <div class="callout">
    <strong>Rancangan Migrasi ke Cloud (Ketentuan 4G):</strong> Untuk skala produksi ribuan stasiun, komponen lokal dapat dipetakan langsung ke layanan managed cloud tanpa mengubah logika inti Python: <code>postgres</code> ke Cloud SQL / Amazon RDS (dengan TLS), <code>mosquitto</code> ke Managed MQTT / Pub/Sub atau Amazon MSK, <code>prefect-worker</code> ke Cloud Run Jobs / ECS Task dengan Secret Manager, serta <code>api</code> dan <code>dashboard</code> ke Cloud Run / ECS di belakang HTTPS Load Balancer.
  </div>

  <div class="page-break"></div>

  <h2>Bagian 7: Hal Penting &amp; Top 8 Pertanyaan Tanya-Jawab Dosen</h2>
  <p>Pastikan kelima anggota Kelompok 6 menguasai 8 pertanyaan kunci berikut sebelum sesi presentasi dan verifikasi BRONE:</p>

  <div class="qa-item">
    <div class="qa-q">1. Kenapa tidak pakai Apache Spark, Kafka, atau Airflow padahal ada di materi?</div>
    <div class="qa-a">Sesuai Catatan Implementasi (hlm. 7 Ketentuan), teknologi disesuaikan dengan volume data dan resource laptop (8-12 GB saat Zoom). Spark/Kafka JVM/Airflow membutuhkan 4-8 GB RAM sendiri. Mosquitto + Python Consumer + Prefect 3 + PostgreSQL memenuhi seluruh pola arsitektur (pub/sub, tumbling window, DLQ, DAG retry, idempotency) dengan footprint ~505 MiB dan throughput 370.93 msg/s.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">2. Apa beda peran Batch dan Stream di sistem kalian?</div>
    <div class="qa-a">Batch (Prefect) memproses data historis terikat (<em>bounded</em>) per jam untuk analitik harian, rekonsiliasi <em>high-watermark</em>, dan evaluasi Before vs After. Stream (MQTT) memproses kejadian kontinu (<em>unbounded</em>) tiap 5 detik untuk pemantauan nyaris real-time, Tumbling Window 1-menit, DLQ, dan peringatan dini AQI/suhu.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">3. Open-Meteo tidak punya WebSocket, apakah jalur streaming kalian benar-benar streaming?</div>
    <div class="qa-a">Ya secara arsitektur pipeline: Open-Meteo menyediakan observasi nyata, lalu <code>stream-producer</code> bertindak sebagai gateway/simulator stasiun cuaca (diperbolehkan di Ketentuan hlm. 2) yang mem-publish telemetry kontinu ke broker Mosquitto; tahap ingestion, windowing, DLQ, dan alerting berjalan sepenuhnya secara <em>event-driven</em>.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">4. Kenapa ada skrip injeksi data cacat (<code>inject_dq_test.py</code>)?</div>
    <div class="qa-a">Data produksi utama 100% asli dari Open-Meteo, namun API publik umumnya terlalu bersih. Skrip injeksi terkontrol (sama seperti metodologi Case Based 01) dipakai khusus untuk membuktikan secara empiris bahwa aturan validasi, karantina, duplikat, O1/O2, dan perbandingan Before vs After benar-benar bekerja.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">5. Bagaimana sistem menjamin tidak ada data ganda saat proses gagal atau diulang?</div>
    <div class="qa-a">Setiap pembacaan memiliki <code>event_id</code> deterministik sebagai Primary Key (<code>ON CONFLICT DO NOTHING</code>) dan seluruh penulisan ke <code>clean.*</code>, <code>audit.row_audit_trail</code>, serta pembaruan <code>audit.watermarks</code> dijalankan dalam satu transaksi atomik PostgreSQL. Jika gagal di tengah atau cek I4 tidak cocok, transaksi di-rollback dan watermark tidak maju.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">6. Kenapa Malang punya 2 stasiun (<code>ST-MLG-01</code> dan <code>ST-MLG-02</code>)?</div>
    <div class="qa-a">Untuk mengimplementasikan aturan deteksi outlier <strong>O2 (deviasi antar-perangkat sekota)</strong> yang pada Case Based 01 masih berupa rencana di Bab 7.2, sehingga sistem dapat membandingkan suhu sebuah stasiun terhadap median stasiun lain di kota dan jendela waktu yang sama.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">7. Mengapa data rusak dan outlier tidak langsung dihapus saja?</div>
    <div class="qa-a">Baris cacat disimpan di <code>clean.quarantine</code> (disertai <code>raw_payload</code> dan kode penolakan) agar tim sumber data dapat mengaudit penyebab kerusakan. Sementara <code>SUSPECT_OUTLIER</code> (O1/O2) hanya ditandai karena lonjakan suhu masih mungkin merupakan peristiwa cuaca nyata, bukan kesalahan sensor.</div>
  </div>
  <div class="qa-item">
    <div class="qa-q">8. Bagaimana pembuktian mekanisme keamanan di sistem kalian?</div>
    <div class="qa-a">Kami menerapkan dan menguji langsung 4 lapis keamanan lewat <code>scripts.test_security</code>: tidak ada secret di repo, role <code>api_readonly</code> ditolak mengakses <code>raw.*</code> maupun <code>INSERT</code>, Mosquitto menolak klien tanpa user/password valid, dan FastAPI mengembalikan 401/403 untuk key tidak valid atau hak akses non-admin.</div>
  </div>

  <div class="footer-note">
    Dokumen Arsitektur &amp; Bekal Presentasi Proyek Akhir PID Kelompok 6 | Folder Deliverable: <code>pid-weather-pipeline/pdf-arsitektur/</code> | Generator: <code>scripts/build_architecture_pdf.py</code>
  </div>

</body>
</html>
"""


def find_browser() -> str:
    for path in CHROME_PATHS:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Chrome or Microsoft Edge executable not found on Windows.")


def build_pdf() -> Path:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    browser = find_browser()

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(HTML_CONTENT)
        tmp_html = Path(tmp.name)

    try:
        cmd = [
            browser,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={PDF_PATH}",
            tmp_html.as_uri(),
        ]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    finally:
        if tmp_html.exists():
            tmp_html.unlink()

    return PDF_PATH


if __name__ == "__main__":
    out_path = build_pdf()
    print(f"PDF generated successfully: {out_path} ({out_path.stat().st_size} bytes)")
