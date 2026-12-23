"""Reproducible extraction of Quasi-BIC dip, FWHM, Q-factor, Sensitivity, and FOM
from Ansys HFSS S21 CSV exports.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def extract_fano_metrics(freq_thz: np.ndarray, s21_db: np.ndarray, f_min: float, f_max: float):
    """Locate the local Quasi-BIC dip, adjacent Fano peak, half-power FWHM, and Q."""
    mask = (freq_thz >= f_min) & (freq_thz <= f_max)
    f = freq_thz[mask]
    db = s21_db[mask]
    t = 10.0 ** (db / 10.0)

    # Local minima inside search window
    min_idx = [i for i in range(1, len(db) - 1) if db[i] < db[i - 1] and db[i] < db[i + 1]]
    if not min_idx:
        return None
    i_dip = min(min_idx, key=lambda idx: db[idx])

    # First local Fano peak above the dip
    pk_idx = [i for i in range(i_dip + 1, len(db) - 1) if db[i] > db[i - 1] and db[i] > db[i + 1]]
    i_pk = pk_idx[0] if pk_idx else int(i_dip + 1 + np.argmax(db[i_dip + 1 :]))

    t_mid = 0.5 * (t[i_dip] + t[i_pk])
    f_left, f_right = None, None
    for i in range(1, i_dip + 1):
        if t[i - 1] >= t_mid > t[i]:
            f_left = f[i - 1] + (t_mid - t[i - 1]) / (t[i] - t[i - 1]) * (f[i] - f[i - 1])
    for i in range(i_dip + 1, i_pk + 1):
        if t[i - 1] <= t_mid < t[i]:
            f_right = f[i - 1] + (t_mid - t[i - 1]) / (t[i] - t[i - 1]) * (f[i] - f[i - 1])

    fwhm_ghz = ((f_right - f_left) * 1000.0) if (f_left and f_right) else ((f[i_pk] - f[i_dip]) * 1000.0)
    q_loaded = (f[i_dip] * 1000.0) / fwhm_ghz
    return {
        "f_dip_thz": float(f[i_dip]),
        "dip_db": float(db[i_dip]),
        "f_pk_thz": float(f[i_pk]),
        "pk_db": float(db[i_pk]),
        "fwhm_ghz": float(fwhm_ghz),
        "q_loaded": float(q_loaded),
    }


def main():
    data_dir = Path(__file__).resolve().parent.parent / "data"

    print("=== 1. Quasi-BIC Asymmetry Sweep (delta) ===")
    df_delta = pd.read_csv(data_dir / "delta_sweep.csv")
    for delta_val, grp in df_delta.groupby("delta [um]"):
        grp = grp.sort_values("Freq [THz]")
        m = extract_fano_metrics(
            grp["Freq [THz]"].to_numpy(),
            grp["dB(S(FloquetPort2:2, FloquetPort1:2)) []"].to_numpy(),
            0.85,
            0.98,
        )
        if m is None:
            print(f"delta={delta_val:4.1f} um | Dark BIC (no local notch)")
        else:
            print(
                f"delta={delta_val:4.1f} um | f_dip={m['f_dip_thz']:.4f} THz ({m['dip_db']:.2f} dB) | "
                f"FWHM={m['fwhm_ghz']:.1f} GHz | Q={m['q_loaded']:.1f}"
            )

    print("\n=== 2. Bio-Analyte Permittivity Sweep ($eps_bio) ===")
    df_bio = pd.read_csv(data_dir / "bio_sweep.csv")
    n_vals, f_vals, fwhm_vals = [], [], []
    for eps_val, grp in df_bio.groupby("$eps_bio []"):
        grp = grp.sort_values("Freq [THz]")
        n_idx = float(np.sqrt(eps_val))
        m = extract_fano_metrics(
            grp["Freq [THz]"].to_numpy(),
            grp["dB(S(FloquetPort2:2, FloquetPort1:2)) []"].to_numpy(),
            0.65,
            1.00,
        )
        n_vals.append(n_idx)
        f_vals.append(m["f_dip_thz"])
        fwhm_vals.append(m["fwhm_ghz"])
        print(
            f"eps={eps_val:.2f} (n={n_idx:.3f}) | f_dip={m['f_dip_thz']:.5f} THz ({m['dip_db']:.2f} dB) | "
            f"FWHM={m['fwhm_ghz']:.1f} GHz | Q={m['q_loaded']:.1f}"
        )

    n_arr, f_arr = np.array(n_vals), np.array(f_vals)
    slope, intercept = np.polyfit(n_arr, f_arr, 1)
    r2 = 1.0 - np.sum((f_arr - (slope * n_arr + intercept)) ** 2) / np.sum((f_arr - np.mean(f_arr)) ** 2)
    sens_ghz_riu = abs(slope) * 1000.0
    avg_fom = sens_ghz_riu / float(np.mean(fwhm_vals))
    print(f"\nSensitivity S = {sens_ghz_riu:.2f} GHz/RIU (R^2 = {r2:.4f}) | Avg FOM = {avg_fom:.2f} RIU^-1")


if __name__ == "__main__":
    main()
