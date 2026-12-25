"""Proses kedatangan pasien puskesmas (Poisson per poli, dengan jam sibuk)."""
import random


def arrival_process(env, mean_interval_min, on_arrival):
    """Generator SimPy: menghasilkan pasien tiap Exp(mean_interval_min)."""
    while True:
        yield env.timeout(random.expovariate(1.0 / mean_interval_min))
        on_arrival()


def arrivals_per_hour(rate_per_hour, hours=8):
    """Perkiraan jumlah kedatangan untuk verifikasi cepat."""
    return rate_per_hour * hours


if __name__ == "__main__":
    print("contoh total kedatangan per hari (poli umum):", arrivals_per_hour(14))
