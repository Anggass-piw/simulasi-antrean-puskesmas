# simulasi-antrean-puskesmas

Simulasi diskrit alur pasien puskesmas (poli -> farmasi) dengan SimPy, sweep jumlah staf, dan grafik waktu tunggu.

## Struktur Proyek

```
simulasi-antrean-puskesmas/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── poli_params.json
├── src/
│   ├── clinic_simpy.py
│   ├── metrics_plot.py
│   ├── patient_arrivals.py
│   ├── staffing_sweep.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/clinic_simpy.py
python src/staffing_sweep.py
python src/metrics_plot.py
```

Konfigurasi ada di `configs/poli_params.json`; grafik di `antrean_puskesmas.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
