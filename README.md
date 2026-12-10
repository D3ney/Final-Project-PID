# Integrated Weather & Air Quality Data Engineering Pipeline (Kelompok 6)

End-to-End Data Engineering Pipeline untuk pemantauan cuaca dan kualitas udara (**Malang [2 stasiun], Jakarta, Medan, Surabaya**) menggunakan **Open-Meteo Public REST API** (jalur Batch + Stream Producer), **Prefect 3**, **Eclipse Mosquitto MQTT**, **PostgreSQL 16 (4 Schema)**, **FastAPI**, dan **Streamlit Dashboard** dalam **Docker Compose** super-ringan (< 1 GB RAM).

---

## 1. Arsitektur End-to-End

```text
                    [ EXTERNAL PUBLIC API: Open-Meteo ]
                   (Weather Forecast/Past + Air Quality)
                          /                        \
        (1) JALUR BATCH  /                          \  (2) JALUR STREAMING
     (Terjadwal - Prefect 3)                     (Kontinu - Tiap 5 detik)
             |                                               |
             v                                               v
  [ Batch Extractor + Watermark ]               [ Stream Producer / Replay ]
  - Incremental load (last_watermark)           - Ambil observasi terbaru Open-Meteo
  - Retry 3x + exponential backoff              - Publish ke MQTT (QoS 1 + Auth)
             |                                               |
             v                                               v
     (PostgreSQL: raw.*)                          [ Eclipse Mosquitto MQTT ]
             |                                    - Topic: weather/+/+/telemetry
             v                                    - DLQ:   weather/dlq
  [ Batch ETL & Data Quality ]                               |
  - Validasi V1-V5 & UTC -> WIB                              v
  - Deduplikasi + Idempotency                    [ Python Stream Consumer ]
  - Join Metadata (cities/stations)              - Filtering & validasi real-time
  - Deteksi Outlier (O1/O2)                      - Tumbling Window 1-menit (avg/max)
  - Atomic Commit + Audit Trail                  - Early Warning Alert (Temp/AQI/Outlier)
             |                                               |
             +-----------------------+-----------------------+
                                     v
                     [ PostgreSQL 16 (Multi-Schema) ]
                     - raw.*        : data mentah + raw JSONB payload
                     - clean.*      : valid readings, quarantine, duplicate_log,
                                      metadata (cities, stations)
                     - analytics.*  : batch_daily_summary, stream_window_1m,
                                      before_after_summary
                     - audit.*      : pipeline_runs, event_logs, row_audit_trail,
                                      watermarks, alerts, system_metrics
                                     |
                     +---------------+---------------+
                     v                               v
         [ FastAPI Serving API ]         [ Streamlit Multi-Page Dashboard ]
         - REST API + Swagger (/docs)    - Tab 1: Live Stream & 1-Min Window
         - Auth X-API-Key (401/403)      - Tab 2: Batch Historical & Before/After
         - /health                       - Tab 3: Data Quality, Karantina & Audit
                                         - Tab 4: System Monitoring, Logs & Alerts
```

---

## 2. Pembagian Peran Kelompok 6

| Anggota | Basis Case Based 01 | Tanggung Jawab Proyek Akhir |
|---|---|---|
| **Dendy Adrian Munthe** | Pagination & Incremental Load | Batch Ingestion (Open-Meteo API), Incremental Load (`audit.watermarks`), Prefect 3 Orchestration, Demo Kegagalan Batch |
| **Agatha Triotama** | Struktur Data & Deteksi Outlier | Database Modeling PostgreSQL (`raw`, `clean`, `analytics`, `audit`), Metadata (`cities`, `stations`), Deteksi Outlier O1 & O2 |
| **Layla ‘Afifah Ramadhani** | Pendahuluan & Idempotency | Jalur Streaming (Mosquitto MQTT, Stream Producer & Consumer, Tumbling Window 1-menit, DLQ), Atomic Transaction & Idempotency |
| **Salwa Hafizhah Zhahirah** | Contoh Data & Zona Waktu | Cleaning, Validasi V1–V5, Normalisasi UTC→WIB, Karantina, Data Serving (FastAPI + Streamlit Analytics & Before/After), Injeksi Uji Data Quality |
| **Zaskia Fitri Nur Azizah** | Alur Integrasi & Logging/Audit | Security 4 Lapis, Structured Logging & Audit Trail, Monitoring Metrik (CPU/RAM/Latency/Throughput), Docker Compose & Pengujian 6 Aspek |

---

## 3. Cara Menjalankan Sistem (Reproducible Setup)

### Prasyarat
- Docker Desktop (dengan Docker Compose v2+) aktif.
- Koneksi internet untuk menarik data Open-Meteo Public API.

### Langkah Instalasi & Jalankan
1. Salin konfigurasi environment jika belum ada:
   ```powershell
   Copy-Item .env.example .env
   ```
   *(File `.env` lokal sudah disiapkan untuk pengujian; jangan pernah commit `.env` ke repository publik.)*
2. Bangun dan jalankan seluruh 8 layanan Docker:
   ```powershell
   docker compose up -d --build
   ```
3. Cek status seluruh container:
   ```powershell
   docker compose ps
   ```
4. Akses antarmuka layanan:
   - **Streamlit Dashboard:** http://localhost:8501
   - **Prefect Server UI:** http://localhost:4200
   - **FastAPI Swagger Docs:** http://localhost:8000/docs
   - **PostgreSQL (host port):** `localhost:5433` (`weather_pipeline_db`)

---

## 4. Menjalankan Pengujian Otomatis (6 Aspek Evaluasi)

Jalankan perintah berikut dari folder `pid-weather-pipeline`:

1. **Security Testing** (FastAPI `401/403/200`, MQTT auth rejection, PostgreSQL `api_readonly` least-privilege):
   ```powershell
   docker compose exec -T api python -m scripts.test_security
   ```
2. **Data Quality & Integration Testing** (Injeksi data cacat terkontrol ke MQTT + Batch, cek karantina, DLQ, duplikat, outlier O1/O2, dan perbandingan Before vs After):
   ```powershell
   docker compose exec -T prefect-worker python -m scripts.inject_dq_test
   ```
3. **Failure Handling Testing** (Simulasi Open-Meteo API gagal -> Prefect retry 3x -> abort aman, watermark tidak berubah, `CRITICAL` alert tercatat):
   ```powershell
   docker compose exec -T prefect-worker python -m scripts.test_failure_batch
   ```
4. **Performance Testing** (Latency p50/p95 FastAPI + burst 100 pesan MQTT end-to-end):
   ```powershell
   docker compose exec -T api python -m scripts.test_performance
   ```

---

## 5. Rancangan Skalabilitas & Deployment Cloud (Ketentuan 4G)

Meskipun implementasi demo berjalan lokal di Docker Compose agar hemat resource (RAM < 1 GB), arsitektur ini dirancang *cloud-ready* dengan pemetaan komponen berikut jika di-deploy ke cloud (misal GCP / AWS):
- **Orchestration (`prefect-worker`):** Cloud Run Jobs / ECS Task dengan jadwal Cloud Scheduler atau Prefect Cloud.
- **Storage (`postgres`):** Managed PostgreSQL (Cloud SQL / Amazon RDS) dengan enkripsi TLS dan secret di Secret Manager.
- **Stream Broker (`mosquitto`):** Managed MQTT / Pub/Sub atau Amazon MSK / Confluent Cloud saat throughput meningkat ke puluhan ribu event/detik.
- **Serving & Dashboard (`api`, `dashboard`):** Containerized Cloud Run / ECS Fargate di belakang HTTPS Load Balancer.
