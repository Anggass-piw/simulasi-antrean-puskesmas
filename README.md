# simulasi-antrean-puskesmas

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi diskrit alur pasien puskesmas (poli -> farmasi) dengan SimPy, sweep jumlah staf, dan grafik waktu tunggu.

![Preview simulasi-antrean-puskesmas](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
