"""Simulasi diskrit alur pasien puskesmas: pendaftaran -> poli -> farmasi."""
import random
import simpy


def simulate_clinic(cfg, pharmacy_servers=None, poli_extra=None, seed=42):
    random.seed(seed)
    env = simpy.Environment()
    pharmacy = simpy.Resource(env, capacity=pharmacy_servers or cfg["pharmacy"]["servers"])
    polis = {}
    for name, p in cfg["poli"].items():
        servers = p["servers"] + (poli_extra or {}).get(name, 0)
        polis[name] = {"res": simpy.Resource(env, capacity=servers), "cfg": p}
    records = []

    def patient(name, t_arrive):
        wait_poli_start = env.now
        with polis[name]["res"].request() as req:
            yield req
            wait_poli = env.now - wait_poli_start
            yield env.timeout(random.expovariate(1.0 / polis[name]["cfg"]["service_mean_min"]))
        t_after_poli = env.now
        with pharmacy.request() as req:
            yield req
            wait_pharm = env.now - t_after_poli
            yield env.timeout(random.expovariate(1.0 / cfg["pharmacy"]["service_mean_min"]))
        records.append({"poli": name, "wait_poli": wait_poli, "wait_pharmacy": wait_pharm,
                        "total_time": env.now - t_arrive})

    def source(name, rate_per_hour):
        mean_interval = 60.0 / rate_per_hour
        while True:
            yield env.timeout(random.expovariate(1.0 / mean_interval))
            t = env.now
            env.process(patient(name, t))

    for name, p in cfg["poli"].items():
        env.process(source(name, p["rate_per_hour"]))
    env.run(until=cfg["clinic_hours_min"])
    import numpy as np
    if not records:
        return {"served": 0}
    def stats(key):
        v = np.array([r[key] for r in records])
        return {"mean": float(v.mean()), "p90": float(np.percentile(v, 90))}
    return {"served": len(records), "wait_poli": stats("wait_poli"), "wait_pharmacy": stats("wait_pharmacy"),
            "total_time": stats("total_time"),
            "pharmacy": {"mean": stats("wait_pharmacy")["mean"], "p90": stats("wait_pharmacy")["p90"]},
            "records": records}


if __name__ == "__main__":
    import json
    from pathlib import Path
    cfg = json.loads((Path(__file__).resolve().parents[1] / "configs/poli_params.json").read_text())
    res = simulate_clinic(cfg)
    print("pasien dilayani:", res["served"], "| rata-rata total waktu (menit):", round(res["total_time"]["mean"], 1))
