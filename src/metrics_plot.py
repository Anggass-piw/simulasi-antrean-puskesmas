"""Plot hasil sweep staf: waktu tunggu vs jumlah petugas, dan pilih rekomendasi."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from staffing_sweep import sweep

ROOT = Path(__file__).resolve().parents[1]


def make_plot(out=ROOT / "antrean_puskesmas.png"):
    rows = sweep()
    base = [r for r in rows if r["tambahan_petugas_umum"] == 0]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    axes[0].plot([r["farmasi"] for r in base], [r["avg_tunggu_farmasi"] for r in base], "o-", color="#1565c0", label="tunggu farmasi")
    axes[0].plot([r["farmasi"] for r in base], [r["avg_total_menit"] for r in base], "s-", color="#c62828", label="total waktu layanan")
    axes[0].set_xlabel("Jumlah petugas farmasi"); axes[0].set_ylabel("Menit"); axes[0].set_title("Waktu tunggu vs petugas farmasi")
    axes[0].legend(); axes[0].grid(alpha=0.3)
    axes[1].bar([f"{r['farmasi']} farmasi + {r['tambahan_petugas_umum']} umum" for r in rows],
                [r["p90_total_menit"] for r in rows], color="#66bb6a")
    axes[1].set_ylabel("p90 total waktu (menit)"); axes[1].set_title("Skenario penambahan staf"); axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(alpha=0.3, axis="y")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    best = min(rows, key=lambda r: r["avg_total_menit"])
    return out, best, rows


if __name__ == "__main__":
    out, best, rows = make_plot()
    print("konfigurasi terbaik:", best)
    print("gambar:", out)
