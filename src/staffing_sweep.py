"""Sweep jumlah petugas farmasi dan poli untuk mencari konfigurasi staf terbaik."""
import json
from pathlib import Path
from clinic_simpy import simulate_clinic

ROOT = Path(__file__).resolve().parents[1]


def load_cfg():
    return json.loads((ROOT / "configs/poli_params.json").read_text())


def sweep():
    cfg = load_cfg()
    reps = cfg.get("replications", 3)
    rows = []
    for servers in cfg["sweep_pharmacy_servers"]:
        for extra in cfg.get("sweep_poli_extra", [0]):
            results = [simulate_clinic(cfg, pharmacy_servers=servers, poli_extra={"Umum": extra}, seed=100 + i) for i in range(reps)]
            rows.append({"farmasi": servers, "tambahan_petugas_umum": extra,
                         "avg_total_menit": round(sum(r["total_time"]["mean"] for r in results) / reps, 1),
                         "avg_tunggu_farmasi": round(sum(r["wait_pharmacy"]["mean"] for r in results) / reps, 1),
                         "p90_total_menit": round(sum(r["total_time"]["p90"] for r in results) / reps, 1)})
    return rows


if __name__ == "__main__":
    for r in sweep():
        print(r)
