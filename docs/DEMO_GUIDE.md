# Panduan Demonstrasi Sistem Langsung (Checklist Ketentuan 7C)

Gunakan urutan ini saat sesi presentasi dan demonstrasi daring bersama dosen pengampu agar ke-9 poin wajib pada Ketentuan 7C tampil jelas tanpa hambatan.

---

## Persiapan 5 Menit Sebelum Masuk Zoom
1. Pastikan seluruh container menyala dan sehat:
   ```powershell
   docker compose ps
   ```
2. Buka 3 tab browser:
   - Tab 1: **Streamlit Dashboard** (`http://localhost:8501`)
   - Tab 2: **Prefect Server UI** (`http://localhost:4200`)
   - Tab 3: **FastAPI Swagger UI** (`http://localhost:8000/docs`)
3. Siapkan satu terminal PowerShell di direktori `d:\UntukAi\pid-weather-pipeline`.

---

## Urutan Demo 1-to-1 Sesuai Ketentuan 7C

### 1. Menampilkan Sumber Data yang Digunakan
- Tunjukkan `src/batch/weather_batch_flow.py` & `src/stream/producer.py` yang memanggil Open-Meteo Weather & Air Quality Public API untuk 4 kota (5 stasiun: Malang Pusat, Malang Utara/UB, Jakarta, Medan, Surabaya).
- Opsional tes cepat ke API eksternal via PowerShell `Invoke-RestMethod` untuk menunjukkan respons JSON langsung.

### 2. Menjalankan Proses Data Ingestion
- **Streaming:** Tunjukkan log `stream-producer` & `stream-consumer` yang mengirim dan menerima event tiap 5 detik:
  ```powershell
  docker compose logs --tail=15 stream-producer stream-consumer
  ```
- **Batch:** Tunjukkan di Prefect UI (`http://localhost:4200`) bahwa deployment `weather-batch-scheduled` aktif dan dapat dijalankan manual (*Quick Run*).

### 3. Menunjukkan Proses ETL/ELT, Batch Processing, dan Stream Processing
- Jelaskan perbedaan peran:
  - **Batch (`weather_batch_flow.py`):** Tarik historis/periodik dengan *incremental high-watermark*, validasi V1–V5, deduplikasi + idempotency, deteksi outlier O1/O2, dan agregasi harian (`analytics.batch_daily_summary`).
  - **Stream (`consumer.py`):** Konsumsi event kontinu via Mosquitto MQTT, validasi instan, *Tumbling Window 1-menit* (`analytics.stream_window_1m`), *early warning alert*, dan *Dead Letter Queue* (`weather/dlq`).

### 4. Menampilkan Data Sebelum dan Sesudah Pemrosesan
- Jalankan skrip injeksi data uji Data Quality:
  ```powershell
  docker compose exec -T prefect-worker python -m scripts.inject_dq_test
  ```
- Buka **Tab 2 (Batch Historical & Before/After)** di Streamlit: tunjukkan bagaimana nilai suhu rusak `999 °C` memengaruhi `rata2_raw_sebelum_cleaning_c` pada data mentah, sementara `rata2_clean_sesudah_c` tetap akurat setelah karantina.

### 5. Menampilkan Penyimpanan Data dan Hasil Pemrosesan
- Jalankan query ringkas ke PostgreSQL untuk menunjukkan 4 schema (`raw`, `clean`, `analytics`, `audit`):
  ```powershell
  docker compose exec -T postgres psql -U postgres -d weather_pipeline_db -c "SELECT 'raw.weather_events' AS tbl, COUNT(*) FROM raw.weather_events UNION ALL SELECT 'clean.weather_readings', COUNT(*) FROM clean.weather_readings UNION ALL SELECT 'clean.quarantine', COUNT(*) FROM clean.quarantine UNION ALL SELECT 'analytics.stream_window_1m', COUNT(*) FROM analytics.stream_window_1m;"
  ```

### 6. Menunjukkan Mekanisme Workflow Orchestration
- Buka **Prefect UI** (`http://localhost:4200`): tunjukkan grafik eksekusi task (`init_batch_run -> extract_open_meteo_data -> stage_raw_records -> transform_and_validate -> load_atomic_and_update_watermark -> refresh_batch_analytics`), jadwal interval 300 detik, dan riwayat status.

### 7. Menampilkan Hasil Akhir melalui Dashboard, Visualisasi, dan REST API
- Tunjukkan **Tab 1 & Tab 2 Streamlit** (KPI 4 kota, grafik streaming real-time, tabel window 1 menit, grafik harian).
- Buka **FastAPI Swagger UI** (`http://localhost:8000/docs`), masukkan header `X-API-Key` (`<API_READONLY_KEY dari .env>`), lalu jalankan `GET /api/v1/weather/latest` dan `GET /api/v1/quality/summary`.

### 8. Menunjukkan Implementasi Keamanan, Monitoring, dan Logging
- Jalankan tes keamanan otomatis:
  ```powershell
  docker compose exec -T api python -m scripts.test_security
  ```
  *(Membuktikan 401 tanpa key, 403 akses admin pakai reader key, penolakan autentikasi MQTT, dan penolakan akses `api_readonly` ke schema `raw` serta operasi tulis.)*
- Buka **Tab 4 Streamlit (Monitoring, Logs & Alerts)** untuk menunjukkan metrik CPU/RAM, latency, throughput, watermark, dan filter log terstruktur.

### 9. Mendemonstrasikan Skenario Kegagalan serta Mekanisme Penanganannya
- **Skenario A (Batch API Failure & Retry):**
  ```powershell
  docker compose exec -T prefect-worker python -m scripts.test_failure_batch
  ```
  Tunjukkan di output & **Tab 4 Streamlit / Prefect UI**: `extract_open_meteo_data` melakukan *retry* 3x dengan backoff, gagal aman sebagai `FAILED_API`, `last_watermark` tidak berubah, dan muncul alert `CRITICAL` di tabel `audit.alerts`.
- **Skenario B (Stream Broker Disconnect & Auto-Reconnect — opsional):**
  ```powershell
  docker compose stop mosquitto; Start-Sleep -Seconds 5; docker compose start mosquitto
  docker compose logs --tail=15 stream-consumer
  ```
  Tunjukkan `stream-consumer` tetap hidup dan otomatis tersambung ulang (*reconnect*) begitu Mosquitto aktif kembali.
