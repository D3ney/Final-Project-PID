import os
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT_DIR / "pdf"
PDF_PATH = PDF_DIR / "Panduan_Menjalankan_PID_Weather_Pipeline.pdf"

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<title>Panduan Menjalankan PID Weather &amp; Air Quality Pipeline</title>
<style>
  @page {
    size: A4;
    margin: 16mm 15mm 18mm 15mm;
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
    font-size: 9.5pt;
    line-height: 1.5;
  }

  .hero {
    background: #0B0F14;
    color: #FFFFFF;
    border-left: 5px solid #00BCD4;
    border-radius: 6px;
    padding: 16px 18px;
    margin-bottom: 14px;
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
    margin: 0 0 6px 0;
    font-size: 16.5pt;
    line-height: 1.25;
    color: #FFFFFF;
  }

  .hero p {
    margin: 0;
    font-size: 9pt;
    color: #CBD5E1;
  }

  .meta-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 14px;
    break-inside: avoid;
  }

  .meta-card {
    background: #F8FAFC;
    border: 1px solid #DCE3EA;
    border-top: 3px solid #00BCD4;
    border-radius: 5px;
    padding: 8px 10px;
  }

  .meta-label {
    font-size: 7.5pt;
    color: #475569;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 0.04em;
  }

  .meta-val {
    font-size: 10pt;
    font-weight: 700;
    color: #0F172A;
    margin-top: 2px;
  }

  h2 {
    font-size: 12pt;
    color: #0B0F14;
    border-bottom: 2px solid #00BCD4;
    padding-bottom: 4px;
    margin: 16px 0 8px 0;
    break-after: avoid;
  }

  h3 {
    font-size: 10pt;
    color: #0F172A;
    margin: 10px 0 5px 0;
    break-after: avoid;
  }

  p {
    margin: 0 0 7px 0;
  }

  ul, ol {
    margin: 0 0 8px 0;
    padding-left: 18px;
  }

  li {
    margin-bottom: 3px;
  }

  code {
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.4pt;
    background: #F1F5F9;
    color: #0F172A;
    padding: 1px 4px;
    border-radius: 3px;
  }

  pre {
    background: #11161C;
    color: #E6EDF3;
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.2pt;
    line-height: 1.42;
    padding: 9px 11px;
    border-radius: 5px;
    border-left: 3px solid #00BCD4;
    margin: 5px 0 10px 0;
    white-space: pre-wrap;
    word-break: break-word;
    break-inside: avoid;
  }

  table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 11px 0;
    font-size: 8.4pt;
    break-inside: avoid;
  }

  th {
    background: #0B0F14;
    color: #FFFFFF;
    text-align: left;
    padding: 6px 8px;
    border: 1px solid #1E293B;
    font-weight: 600;
  }

  th code {
    background: #1E293B;
    color: #00BCD4;
  }

  td {
    padding: 5px 8px;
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
    padding: 8px 11px;
    margin: 8px 0 10px 0;
    font-size: 8.7pt;
    break-inside: avoid;
  }

  .callout strong {
    color: #0F172A;
  }

  .page-break {
    break-before: page;
  }

  .footer-note {
    margin-top: 14px;
    padding-top: 8px;
    border-top: 1px solid #DCE3EA;
    font-size: 8pt;
    color: #64748B;
    text-align: center;
  }
</style>
</head>
<body>

  <div class="hero">
    <div class="hero-kicker">FINAL PROJECT PID | KELOMPOK 6 | OPERATIONAL RUNBOOK</div>
    <h1>Panduan Menjalankan End-to-End Weather &amp; Air Quality Pipeline</h1>
    <p>Dokumentasi lengkap struktur folder, instalasi Docker Compose, antarmuka pengguna, pengujian otomatis 6 aspek, dan pemecahan masalah untuk folder proyek <code>pid-weather-pipeline</code>.</p>
  </div>

  <div class="meta-strip">
    <div class="meta-card">
      <div class="meta-label">Cakupan Wilayah</div>
      <div class="meta-val">4 Kota (5 Stasiun)</div>
    </div>
    <div class="meta-card">
      <div class="meta-label">Layanan Docker</div>
      <div class="meta-val">8 Container (~505 MiB)</div>
    </div>
    <div class="meta-card">
      <div class="meta-label">Sumber Data</div>
      <div class="meta-val">Open-Meteo Public API</div>
    </div>
    <div class="meta-card">
      <div class="meta-label">Penyimpanan</div>
      <div class="meta-val">PostgreSQL 16 (4 Schema)</div>
    </div>
  </div>

  <h2>Bagian 1: Ringkasan Proyek &amp; Pembagian Peran Kelompok 6</h2>
  <p>Sistem ini mengimplementasikan pipeline Data Engineering terintegrasi untuk pemantauan cuaca dan kualitas udara di <strong>4 kota Indonesia</strong>: <strong>Malang</strong> (2 stasiun: <code>ST-MLG-01</code> Malang Pusat dan <code>ST-MLG-02</code> Malang Utara/UB untuk pengujian outlier antar-stasiun O2), <strong>Jakarta</strong> (<code>ST-JKT-01</code>), <strong>Medan</strong> (<code>ST-MDN-01</code>), dan <strong>Surabaya</strong> (<code>ST-SBY-01</code>).</p>
  <ul>
    <li><strong>Jalur Batch (Prefect 3):</strong> Menarik data historis per jam dari Open-Meteo Weather &amp; Air Quality API dengan <em>incremental high-watermark</em>, validasi V1-V5, normalisasi waktu UTC ke WIB, deduplikasi &amp; idempotency, deteksi outlier O1/O2, dan agregasi harian.</li>
    <li><strong>Jalur Streaming (Mosquitto MQTT):</strong> Mengambil observasi terkini Open-Meteo lalu mem-publish event tiap 5 detik ke broker MQTT terautentikasi, diproses secara kontinu dengan <em>Tumbling Window 1-menit</em>, peringatan dini, dan Dead Letter Queue (<code>weather/dlq</code>).</li>
    <li><strong>Serving &amp; Visualisasi:</strong> FastAPI REST API dengan proteksi <code>X-API-Key</code> + role database read-only (<code>api_readonly</code>) dan Streamlit Dashboard 4 tab bertema gelap-cyan.</li>
  </ul>

  <table>
    <thead>
      <tr>
        <th>Anggota Kelompok 6</th>
        <th>NIM</th>
        <th>Tanggung Jawab Utama pada Proyek Akhir</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Dendy Adrian Munthe</td>
        <td>245150300111051</td>
        <td>Batch Ingestion Open-Meteo, Incremental Load (<code>audit.watermarks</code>), Prefect 3 Orchestration, Demo Kegagalan Batch</td>
      </tr>
      <tr>
        <td>Agatha Triotama</td>
        <td>245150300111020</td>
        <td>Database Modeling PostgreSQL (<code>raw</code>, <code>clean</code>, <code>analytics</code>, <code>audit</code>), Metadata Kota/Stasiun, Deteksi Outlier O1 &amp; O2</td>
      </tr>
      <tr>
        <td>Layla 'Afifah Ramadhani</td>
        <td>245150301111007</td>
        <td>Jalur Streaming MQTT (Producer, Consumer, Tumbling Window 1-menit, DLQ), Transaksi Atomik &amp; Idempotency</td>
      </tr>
      <tr>
        <td>Salwa Hafizhah Zhahirah</td>
        <td>245150301111006</td>
        <td>Cleaning, Validasi V1-V5, Normalisasi UTC-WIB, Karantina, FastAPI &amp; Streamlit Analytics (Before vs After)</td>
      </tr>
      <tr>
        <td>Zaskia Fitri Nur Azizah</td>
        <td>245150300111005</td>
        <td>Keamanan 4 Lapis, Structured Logging &amp; Audit Trail, Metrik Monitoring (CPU/RAM/Latency), Docker Compose &amp; Pengujian 6 Aspek</td>
      </tr>
    </tbody>
  </table>

  <h2>Bagian 2: Peta Lengkap Struktur Folder &amp; Fungsi Setiap File</h2>
  <pre>pid-weather-pipeline/
|-- .env / .env.example          # Konfigurasi environment &amp; kredensial lokal (jangan commit .env)
|-- .gitignore                   # Mengecualikan .env, __pycache__, .venv, dan cache lokal
|-- Dockerfile                   # Image Python 3.12-slim bersama untuk API, Dashboard, Worker, Stream
|-- docker-compose.yml           # Orkestrasi 8 layanan container dengan batasan RAM &amp; healthcheck
|-- requirements.txt             # Daftar library Python (Prefect 3, FastAPI, Streamlit, paho-mqtt, dll.)
|-- README.md                    # Dokumentasi ringkas setup, arsitektur, dan rancangan cloud
|-- .streamlit/config.toml       # Tema gelap (#000000/#1A1A1A), aksen cyan (#00BCD4), font monospace
|-- db/init/                     # Skrip inisialisasi PostgreSQL otomatis saat volume pertama dibuat
|-- mosquitto/mosquitto.conf     # Konfigurasi broker MQTT port 1883 (0.0.0.0) &amp; wajib autentikasi
|-- src/                         # Kode sumber pipeline (common, batch, stream, api, dashboard)
|-- scripts/                     # Skrip pengujian otomatis 6 aspek &amp; generator PDF panduan ini
|-- docs/DEMO_GUIDE.md           # Checklist urutan demonstrasi langsung 9 poin sesuai Ketentuan 7C
|-- anti-slop/                   # Laporan audit UI (audit-001) &amp; laporan perbaikan UI (fix-report-001)
|-- pdf/                         # Folder deliverable PDF panduan operasional ini</pre>

  <table>
    <thead>
      <tr>
        <th>Folder / File</th>
        <th>Peran &amp; Penjelasan Teknis</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>db/init/01_init_roles.sh</code></td>
        <td>Membuat dua role PostgreSQL berhak akses minimal: <code>etl_writer</code> dan <code>api_readonly</code>.</td>
      </tr>
      <tr>
        <td><code>db/init/02_schema.sql</code></td>
        <td>Membangun 4 schema (<code>raw</code>, <code>clean</code>, <code>analytics</code>, <code>audit</code>), seed 4 kota &amp; 5 stasiun, fungsi <code>audit.acknowledge_alert</code>, serta hak akses <code>SELECT</code> saja untuk <code>api_readonly</code> tanpa akses ke <code>raw</code>.</td>
      </tr>
      <tr>
        <td><code>mosquitto/mosquitto.conf</code></td>
        <td>Mengaktifkan listener <code>1883 0.0.0.0</code> dengan <code>allow_anonymous false</code> dan file password <code>/tmp/passwd</code> yang digenerate dari <code>.env</code>.</td>
      </tr>
      <tr>
        <td><code>src/common/</code></td>
        <td><code>config.py</code> (baca <code>.env</code>), <code>db.py</code> (koneksi &amp; helper audit/alert/metrics), <code>logging_utils.py</code> (JSON logger + persist ke DB), dan <code>validator.py</code> (validasi V1-V5, normalisasi T1-T6, outlier O1/O2).</td>
      </tr>
      <tr>
        <td><code>src/batch/weather_batch_flow.py</code></td>
        <td>Prefect 3 Flow berjadwal tiap 300 detik: tarik Open-Meteo + incremental watermark, staging ke <code>raw</code>, validasi, deduplikasi, transaksi atomik ke <code>clean</code>, refresh analitik &amp; <code>before_after_summary</code>, serta hook <code>on_failure</code>.</td>
      </tr>
      <tr>
        <td><code>src/stream/producer.py</code></td>
        <td>Mengambil kondisi terkini Open-Meteo tiap 5 menit dan mem-publish event JSON ke topik <code>weather/{city}/{station}/telemetry</code> (QoS 1) setiap 5 detik.</td>
      </tr>
      <tr>
        <td><code>src/stream/consumer.py</code></td>
        <td>Subscribe ke MQTT, memproses validasi real-time, mengirim pesan cacat ke <code>weather/dlq</code> &amp; <code>clean.quarantine</code>, menghitung Tumbling Window 1-menit, dan memicu alert suhu/AQI/outlier.</td>
      </tr>
      <tr>
        <td><code>src/api/main.py</code></td>
        <td>FastAPI Serving Layer dengan header <code>X-API-Key</code> (reader vs admin), Swagger UI kustom tema gelap-cyan di <code>/docs</code>, serta endpoint <code>/health</code> dan <code>/api/v1/*</code>.</td>
      </tr>
      <tr>
        <td><code>src/dashboard/app.py</code></td>
        <td>Dashboard Streamlit 4 tab bertema gelap-cyan: Live Streaming, Batch &amp; Before/After, Data Quality &amp; Audit Trail, serta Monitoring, Logs &amp; Prefect Orchestration.</td>
      </tr>
      <tr>
        <td><code>scripts/</code></td>
        <td>Berisi <code>test_security.py</code>, <code>inject_dq_test.py</code>, <code>test_failure_batch.py</code>, <code>test_performance.py</code>, dan <code>build_guide_pdf.py</code>.</td>
      </tr>
    </tbody>
  </table>

  <div class="page-break"></div>

  <h2>Bagian 3: Prasyarat &amp; Instalasi Langkah demi Langkah</h2>
  <h3>3.1 Prasyarat Perangkat</h3>
  <ul>
    <li><strong>Docker Desktop</strong> aktif di Windows (status <em>Engine running</em> di pojok kiri bawah).</li>
    <li>Koneksi internet aktif untuk mengambil data cuaca &amp; kualitas udara dari Open-Meteo Public API.</li>
    <li>RAM minimal 8 GB (total pemakaian seluruh 8 container hanya sekitar <strong>505 MiB</strong>).</li>
  </ul>

  <h3>3.2 Langkah Menjalankan Pertama Kali (atau Setelah Clone Git)</h3>
  <p>Buka terminal <strong>PowerShell</strong> lalu arahkan ke folder proyek:</p>
  <pre>Set-Location d:\UntukAi\pid-weather-pipeline</pre>
  <p>Jika file <code>.env</code> belum ada (misalnya saat anggota kelompok baru melakukan <code>git clone</code>), salin template environment terlebih dahulu:</p>
  <pre>Copy-Item .env.example .env</pre>

  <div class="callout">
    <strong>Catatan Keamanan Kredensial:</strong> File <code>.env</code> sudah diabaikan oleh <code>.gitignore</code> agar password PostgreSQL, MQTT, dan API Key tidak ikut ter-commit ke GitHub. Nilai konfigurasi lokal tersedia pada <code>.env</code> (salin dari <code>.env.example</code>), antara lain port PostgreSQL host <code>5433</code> (tidak bentrok dengan PostgreSQL lokal port <code>5432</code>), <code>API_READONLY_KEY</code>, dan <code>API_ADMIN_KEY</code>.
  </div>

  <p>Bangun image Docker dan nyalakan seluruh 8 layanan di latar belakang:</p>
  <pre>docker compose up -d --build</pre>
  <p>Tunggu sekitar 15 sampai 30 detik, lalu pastikan seluruh container berstatus <code>Up</code> / <code>healthy</code>:</p>
  <pre>docker compose ps</pre>

  <table>
    <thead>
      <tr>
        <th>Nama Container</th>
        <th>Port Host</th>
        <th>Peran dalam Arsitektur Pipeline</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>pid_postgres</code></td>
        <td><code>5433</code></td>
        <td>Database PostgreSQL 16 (4 schema: <code>raw</code>, <code>clean</code>, <code>analytics</code>, <code>audit</code>)</td>
      </tr>
      <tr>
        <td><code>pid_mosquitto</code></td>
        <td><code>1883</code></td>
        <td>Broker MQTT Eclipse Mosquitto 2 dengan autentikasi username/password</td>
      </tr>
      <tr>
        <td><code>pid_prefect_server</code></td>
        <td><code>4200</code></td>
        <td>Prefect 3 Server dan Web UI orkestrasi workflow</td>
      </tr>
      <tr>
        <td><code>pid_prefect_worker</code></td>
        <td>Internal</td>
        <td>Menjalankan batch awal saat startup lalu melayani schedule tiap 300 detik</td>
      </tr>
      <tr>
        <td><code>pid_stream_producer</code></td>
        <td>Internal</td>
        <td>Mengambil snapshot Open-Meteo dan mem-publish telemetry ke MQTT tiap 5 detik</td>
      </tr>
      <tr>
        <td><code>pid_stream_consumer</code></td>
        <td>Internal</td>
        <td>Validasi streaming real-time, Tumbling Window 1-menit, DLQ, dan early-warning alert</td>
      </tr>
      <tr>
        <td><code>pid_api</code></td>
        <td><code>8000</code></td>
        <td>FastAPI Serving Layer dengan role <code>api_readonly</code> dan Swagger UI gelap-cyan</td>
      </tr>
      <tr>
        <td><code>pid_dashboard</code></td>
        <td><code>8501</code></td>
        <td>Streamlit Dashboard 4 tab (Analytics, Data Quality, Monitoring, Prefect Panel)</td>
      </tr>
    </tbody>
  </table>

  <h2>Bagian 4: Cara Menggunakan Setiap Antarmuka (UI &amp; Database)</h2>
  <table>
    <thead>
      <tr>
        <th>Layanan</th>
        <th>Alamat Browser</th>
        <th>Apa yang Bisa Dilihat &amp; Diuji</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Streamlit Dashboard</strong></td>
        <td><code>http://localhost:8501</code></td>
        <td>
          <strong>Sidebar:</strong> Tombol <em>Refresh Data Pipeline</em>, filter kota, slider rentang jam, serta tautan ke <code>:8000/docs</code> dan <code>:4200</code>.<br />
          <strong>Tab 1:</strong> Kartu kota prioritas (AQI tertinggi), grafik suhu &amp; AQI MQTT, tabel Tumbling Window 1-menit.<br />
          <strong>Tab 2:</strong> Tabel <em>Before vs After Cleaning</em>, grafik &amp; tabel ringkasan harian batch.<br />
          <strong>Tab 3:</strong> Gate konsistensi I4, distribusi &amp; tabel karantina, outlier O1/O2, log duplikat, audit trail baris.<br />
          <strong>Tab 4:</strong> Status Prefect 3 REST API, alert aktif, riwayat batch, watermark, grafik CPU/RAM/latency, dan log terstruktur.
        </td>
      </tr>
      <tr>
        <td><strong>FastAPI Swagger Docs</strong></td>
        <td><code>http://localhost:8000/docs</code></td>
        <td>
          Klik endpoint seperti <code>GET /api/v1/weather/latest</code> atau <code>GET /api/v1/quality/summary</code>, pilih <em>Try it out</em>, isi header <code>X-API-Key</code> dengan nilai <code>API_READONLY_KEY</code> dari <code>.env</code>, lalu klik <em>Execute</em>. Untuk endpoint admin <code>POST /api/v1/alerts/{alert_id}/ack</code>, gunakan nilai <code>API_ADMIN_KEY</code> dari <code>.env</code>.
        </td>
      </tr>
      <tr>
        <td><strong>Prefect 3 Server UI</strong></td>
        <td><code>http://localhost:4200</code></td>
        <td>Melihat grafik DAG task batch, status <em>Completed</em> atau <em>Failed</em>, riwayat retry, dan jadwal deployment <code>weather-batch-scheduled</code>.</td>
      </tr>
    </tbody>
  </table>

  <p>Untuk memeriksa isi tabel PostgreSQL secara langsung lewat terminal (misalnya saat demo poin 7C.5):</p>
  <pre>docker compose exec -T postgres psql -U postgres -d weather_pipeline_db -c "SELECT 'raw.weather_events' AS tbl, COUNT(*) FROM raw.weather_events UNION ALL SELECT 'clean.weather_readings', COUNT(*) FROM clean.weather_readings UNION ALL SELECT 'clean.quarantine', COUNT(*) FROM clean.quarantine UNION ALL SELECT 'analytics.stream_window_1m', COUNT(*) FROM analytics.stream_window_1m;"</pre>

  <div class="page-break"></div>

  <h2>Bagian 5: Menjalankan 4 Skrip Pengujian Otomatis &amp; Demo Kegagalan</h2>
  <p>Seluruh skrip di folder <code>scripts/</code> dijalankan di dalam jaringan container Docker memakai <code>docker compose exec -T</code> agar langsung terhubung ke PostgreSQL, Mosquitto, dan FastAPI.</p>

  <h3>5.1 Security Testing (Keamanan 4 Lapis)</h3>
  <pre>docker compose exec -T api python -m scripts.test_security</pre>
  <ul>
    <li><strong>Yang diuji:</strong> FastAPI menolak request tanpa/salah key (<code>401</code>), menolak key reader di endpoint admin (<code>403</code>), menerima key valid (<code>200</code>); Mosquitto menolak client tanpa kredensial valid; PostgreSQL role <code>api_readonly</code> ditolak membaca schema <code>raw.*</code> maupun <code>INSERT</code>.</li>
  </ul>

  <h3>5.2 Data Quality &amp; Before/After Testing</h3>
  <pre>docker compose exec -T prefect-worker python -m scripts.inject_dq_test</pre>
  <ul>
    <li><strong>Yang diuji:</strong> Menyuntikkan payload JSON rusak (<code>MALFORMED_JSON</code> ke topik <code>weather/dlq</code>), suhu <code>999</code> dan <code>null</code> (<code>INVALID_TEMP</code>), AQI <code>-50</code> (<code>INVALID_AQI</code>), format waktu invalid (<code>INVALID_FORMAT</code>), stasiun <code>ST-999</code> (<code>UNKNOWN_STATION</code>), duplikat berkonflik, lonjakan <code>O1_SPIKE</code>, dan deviasi antar-stasiun Malang <code>O2_CITY_DEVIATION</code>.</li>
    <li><strong>Dampak yang terlihat di Tab 2 Dashboard:</strong> Rata-rata suhu mentah Kota Malang melonjak ke sekitar <code>34.02 C</code> akibat nilai <code>999 C</code>, sementara rata-rata bersih tetap akurat di kisaran <code>25.83 C</code>.</li>
  </ul>

  <h3>5.3 Failure Handling Testing (Simulasi Kegagalan Batch API)</h3>
  <pre>docker compose exec -T prefect-worker python -m scripts.test_failure_batch</pre>
  <ul>
    <li><strong>Yang diuji:</strong> Mengarahkan batch extractor ke URL yang tidak dapat dijangkau. Task melakukan 3x retry dengan exponential backoff, membatalkan eksekusi secara aman (<code>FAILED_API</code>), menjaga <code>audit.watermarks</code> tidak berubah, dan mencatat alert <code>CRITICAL</code> ke <code>audit.alerts</code>.</li>
  </ul>

  <h3>5.4 Performance Benchmark (Latency &amp; Throughput)</h3>
  <pre>docker compose exec -T api python -m scripts.test_performance</pre>
  <ul>
    <li><strong>Hasil terverifikasi pada pengujian sistem:</strong> FastAPI <code>p50 = 11.58 ms</code>, <code>p95 = 18.83 ms</code> (20 request); burst 100 pesan MQTT tersimpan penuh ke PostgreSQL dalam <code>0.27 s</code> (<code>370.93 msg/s</code>).</li>
  </ul>

  <h3>5.5 Demo Kegagalan Broker Streaming (Opsional Saat Presentasi)</h3>
  <pre>docker compose stop mosquitto; Start-Sleep -Seconds 5; docker compose start mosquitto
docker compose logs --tail=15 stream-consumer</pre>
  <p>Perintah di atas membuktikan <code>stream-consumer</code> tidak crash saat Mosquitto mati sementara, melainkan otomatis melakukan <em>reconnect</em> dan lanjut berlangganan topik begitu broker aktif kembali.</p>

  <h2>Bagian 6: Operasi Harian, Reset Sebelum Demo, &amp; Troubleshooting</h2>
  <h3>6.1 Perintah Operasi Sehari-hari</h3>
  <table>
    <thead>
      <tr>
        <th>Kebutuhan</th>
        <th>Perintah PowerShell (di folder <code>pid-weather-pipeline</code>)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Menyalakan ulang seluruh layanan</td>
        <td><code>docker compose up -d</code></td>
      </tr>
      <tr>
        <td>Rebuild setelah mengubah kode Python/UI</td>
        <td><code>docker compose up -d --build</code></td>
      </tr>
      <tr>
        <td>Mematikan layanan (data database tetap aman)</td>
        <td><code>docker compose down</code></td>
      </tr>
      <tr>
        <td>Reset total database &amp; mulai bersih dari nol</td>
        <td><code>docker compose down -v; docker compose up -d</code></td>
      </tr>
      <tr>
        <td>Memantau penggunaan RAM/CPU tiap container</td>
        <td><code>docker stats --no-stream</code></td>
      </tr>
      <tr>
        <td>Melihat log layanan tertentu</td>
        <td><code>docker compose logs --tail=30 prefect-worker stream-consumer</code></td>
      </tr>
    </tbody>
  </table>

  <h3>6.2 Solusi Cepat Kendala Umum</h3>
  <table>
    <thead>
      <tr>
        <th>Gejala Kendala</th>
        <th>Penyebab Umum</th>
        <th>Langkah Perbaikan</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>docker compose</code> gagal dengan error daemon/pipe</td>
        <td>Docker Desktop belum menyala atau WSL2 belum siap</td>
        <td>Buka aplikasi Docker Desktop, tunggu ikon status hijau (Engine running), lalu ulangi <code>docker compose up -d</code>.</td>
      </tr>
      <tr>
        <td>Dashboard tampil kosong sesaat setelah reset <code>-v</code></td>
        <td>Batch awal dan stream baru berjalan ~10-20 detik</td>
        <td>Tunggu 20 detik lalu klik tombol <em>Refresh Data Pipeline</em> di sidebar Dashboard.</td>
      </tr>
      <tr>
        <td>FastAPI mengembalikan HTTP <code>401</code> atau <code>403</code></td>
        <td>Header <code>X-API-Key</code> kosong, salah, atau memakai key reader pada route admin</td>
        <td>Cek nilai <code>API_READONLY_KEY</code> dan <code>API_ADMIN_KEY</code> di file <code>.env</code> lalu masukkan ke header <code>X-API-Key</code>.</td>
      </tr>
      <tr>
        <td>Gagal tarik data Open-Meteo saat batch/stream</td>
        <td>Koneksi internet laptop terputus atau timeout</td>
        <td>Pastikan internet aktif; stream producer tetap menggunakan snapshot cache terakhir, sedangkan batch otomatis retry 3x.</td>
      </tr>
    </tbody>
  </table>

  <div class="footer-note">
    Dokumen Panduan Operasional Proyek Akhir PID Kelompok 6 | Folder Deliverable: <code>pid-weather-pipeline/pdf/</code> | Generator: <code>scripts/build_guide_pdf.py</code>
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
