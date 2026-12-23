# Flexible Polyimide Quasi-BIC Terahertz Metamaterial Biosensor

Full-wave electromagnetic design and sensitivity characterization of a conformable **sub-terahertz Quasi-Bound State in the Continuum (Quasi-BIC) metasurface biosensor** on thin polyimide (`25 um`), simulated in **Ansys HFSS 2025 R2.4**.

By introducing a controlled geometric asymmetry ($\delta$) into a dual-gap split-ring resonator (aSRR), a symmetry-protected "dark" BIC mode is coupled to free-space illumination as a sharp asymmetric Fano resonance around **`0.915 THz`**, enabling label-free refractive-index sensing across biologically relevant dielectric regimes ($n = 1.00\text{–}1.58$) with **`286.6 GHz/RIU`** sensitivity ($R^2 = 0.9965$) and **`6.30 RIU⁻¹`** average Figure of Merit (FOM).

---

## Key Highlights

- **Symmetry-Protected Quasi-BIC Proof:** Symmetric unit cell ($\delta = 0\;\mu\text{m}$) exhibits zero radiative coupling at `~0.92 THz` (dark BIC state), while breaking symmetry ($\delta = 4 \to 16\;\mu\text{m}$) unlocks a tunable Fano dip with loaded $Q$-factors from **`46.4` down to `13.2`**.
- **High-Linearity Bio-Sensing (`delta = 12 um`, `t_bio = 5 um`):** Across $\varepsilon_{\text{bio}} = 1.00 \to 2.50$ ($n = 1.000 \to 1.581$, spanning air, aqueous buffer, glucose/protein solutions, and cellular/lipid films), the Quasi-BIC notch redshifts by **`166.25 GHz`** (`0.91500 THz` $\to$ `0.74875 THz`).
- **Sensitivity & FOM:** Linear sensitivity **$S = 286.6\;\text{GHz/RIU}$** ($R^2 = 0.9965$), average **$\text{FOM} = 6.30\;\text{RIU}^{-1}$** (reaching **`7.13 RIU⁻¹`** at $n = 1.581$).

---

## Architecture & HFSS Simulation Setup

### Unit-Cell Geometry & Materials
| Parameter | Value | Description |
| :--- | :--- | :--- |
| Period ($P_x, P_y$) | `120 um` | Sub-wavelength unit-cell pitch (non-diffractive across `0.4–1.3 THz`) |
| Substrate | `Polyimide` | $\varepsilon_r = 3.5$, $\tan\delta = 0.004$, thickness $h_s = 25\;\mu\text{m}$ |
| Resonator Ring | `Gold (2D Sheet)` | Outer side $L = 80\;\mu\text{m}$, width $w = 6\;\mu\text{m}$, $\sigma = 4.1\times 10^7\;\text{S/m}$ |
| Capacitive Gaps ($g$) | `4 um` | Dual gaps on opposing vertical arms; left gap shifted by $\delta$ |
| Asymmetry Offset ($\delta$) | `0 – 16 um` | Symmetry-breaking tuning knob (`12 um` locked for bio-sensing) |
| Bio-Analyte Overlayer | `t_bio = 5 um` | Variable $\varepsilon_{\text{bio}} \in [1.00, 2.50]$, $\tan\delta = 0.02$ |

### Solver Configuration (`Ansys HFSS 2025 R2.4`, Driven Modal)
- **Boundary Conditions:** Coupled `Lattice Pair` periodic walls along $\pm X$ and $\pm Y$; `Finite Conductivity` (`4.1e7 S/m`) on the 2D gold aSRR sheet.
- **Excitations:** Dual `Floquet Ports` (`TE(0,0)` and `TM(0,0)`) positioned `200 um` above/below the stack and **de-embedded** to the analyte and substrate interfaces.
- **Mesh & Convergence:** `3 um` length-based local mesh refinement on the resonator; adaptive solution at `1.0 THz` (`Max Delta S <= 0.01`, Interpolating sweep).

---

## Results

### 1. Symmetry-Breaking Quasi-BIC Mode & $Q$-Factor Tuning
![Quasi-BIC asymmetry sweep and Q-factor tuning](figures/fig1_qbic_asymmetry.svg)

In Mode 2 ($E$-field parallel to the gapped arms), two distinct resonances appear:
1. **Antisymmetric Quasi-BIC Mode (`~0.908–0.923 THz`):** Opposing arm currents cancel radiation at $\delta = 0\;\mu\text{m}$ (dark BIC). Increasing $\delta$ gradually opens radiative coupling, deepening the Fano notch while trading loaded $Q$ against contrast:
2. **Bright Symmetric Dipole Mode (`~1.250–1.303 THz`):** In-phase arm currents radiate strongly (`-20.1` to `-23.6 dB`) regardless of $\delta$.

| Asymmetry $\delta$ | Quasi-BIC Dip ($f_{\text{dip}}$) | Dip Depth | Fano Peak ($f_{\text{pk}}$) | FWHM | Loaded $Q$ | Bright Dipole Dip |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0 um` | *None (Dark BIC)* | — | — | — | — | `1.2500 THz` (`-23.63 dB`) |
| `4 um` | `0.9225 THz` | `-3.11 dB` | `0.9450 THz` (`-2.58 dB`) | `19.9 GHz` | `46.4` | `1.2525 THz` (`-23.27 dB`) |
| `8 um` | `0.9200 THz` | `-4.97 dB` | `0.9575 THz` (`-2.22 dB`) | `36.5 GHz` | `25.2` | `1.2650 THz` (`-22.47 dB`) |
| `12 um` | `0.9150 THz` | `-6.91 dB` | `0.9650 THz` (`-1.74 dB`) | `52.5 GHz` | `17.4` | `1.2825 THz` (`-21.38 dB`) |
| `16 um` | `0.9075 THz` | `-8.46 dB` | `0.9700 THz` (`-1.33 dB`) | `69.0 GHz` | `13.2` | `1.3025 THz` (`-20.11 dB`) |

---

### 2. Biomedical Dielectric Sensing (`delta = 12 um`, `t_bio = 5 um`)
![Bio-analyte redshift and refractive-index sensitivity](figures/fig2_bio_sensitivity.svg)

| $\varepsilon_{\text{bio}}$ | Refractive Index ($n$) | Representative Bio-Target | Dip ($f_{\text{dip}}$) | Dip Depth | FWHM | Loaded $Q$ |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `1.00` | `1.000` | Air baseline | `0.91500 THz` | `-6.91 dB` | `52.5 GHz` | `17.4` |
| `1.25` | `1.118` | Low-density dielectric | `0.87625 THz` | `-6.63 dB` | `49.7 GHz` | `17.6` |
| `1.50` | `1.225` | Dilute film | `0.84250 THz` | `-6.41 dB` | `46.9 GHz` | `18.0` |
| `1.75` | `1.323` | Aqueous buffer / water | `0.81375 THz` | `-6.30 dB` | `45.0 GHz` | `18.1` |
| `2.00` | `1.414` | Glucose / protein solution | `0.79125 THz` | `-6.18 dB` | `43.0 GHz` | `18.4` |
| `2.25` | `1.500` | Cellular / lipid layer | `0.76625 THz` | `-6.00 dB` | `41.4 GHz` | `18.5` |
| `2.50` | `1.581` | Dense biomolecular film | `0.74875 THz` | `-5.98 dB` | `40.2 GHz` | `18.6` |

- **Linear Sensitivity ($S$):** **`286.59 GHz/RIU`** ($R^2 = 0.9965$)
- **Biomedical Aqueous-to-Cellular Window ($n = 1.323 \to 1.500$):** **`47.50 GHz`** shift
- **Average Figure of Merit ($\text{FOM}$):** **`6.30 RIU⁻¹`** (`7.13 RIU⁻¹` at $n = 1.581$)

---

## Repository Structure

```text
Polyimide-qBIC-THz-Biosensor/
├── README.md
├── data/
│   ├── delta_sweep.csv         # HFSS S21 across asymmetry delta = 0..16 um (0.4-1.4 THz)
│   └── bio_sweep.csv           # HFSS S21 across bio-analyte eps_bio = 1.0..2.5 (0.6-1.1 THz)
├── figures/
│   ├── fig1_qbic_asymmetry.svg # Dark BIC vs Quasi-BIC spectra + Q/FWHM scaling
│   └── fig2_bio_sensitivity.svg# Redshift spectra + linear sensitivity fit
└── scripts/
    └── analyze_s21.py          # Reproducible extraction of dip, FWHM, Q, S, and FOM
```

---

## Reproducing the Numerical Analysis

```bash
python scripts/analyze_s21.py
```

*Requires `numpy` and `pandas` (standard scientific Python stack).*

## Future Extensions
- Replace constant-$\tan\delta$ analyte with dispersive **Debye water/glucose permittivity** datasets at sub-THz frequencies.
- Extend unit-cell analysis to finite curved $3 \times 3$ arrays on polyimide to decouple mechanical bending drift from biological permittivity shifts.
