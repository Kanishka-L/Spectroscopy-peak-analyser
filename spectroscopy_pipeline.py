%mamba install pandas scipy

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import find_peaks


def main() -> None:
    # Wavenumber axis typical for FTIR spectra (cm^-1)
    wavenumber = np.linspace(400, 4000, 1700)

    # Simulated baseline + characteristic absorption peaks
    baseline = 0.04 + 0.000015 * (wavenumber - 400)
    peaks_spec = (
        0.42 * np.exp(-0.5 * ((wavenumber - 3350) / 85) ** 2)
        + 0.28 * np.exp(-0.5 * ((wavenumber - 1720) / 28) ** 2)
        + 0.35 * np.exp(-0.5 * ((wavenumber - 1100) / 45) ** 2)
    )
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 0.005, size=wavenumber.size)
    raw_absorbance = baseline + peaks_spec + noise

    df = pd.DataFrame({"wavenumber_cm_1": wavenumber, "raw_absorbance": raw_absorbance})

    # Fit and subtract a low-order baseline
    poly_coeffs = np.polyfit(df["wavenumber_cm_1"], df["raw_absorbance"], deg=2)
    fitted_baseline = np.polyval(poly_coeffs, df["wavenumber_cm_1"])
    df["corrected_absorbance"] = df["raw_absorbance"] - fitted_baseline

    # Detect prominent peaks
    peak_indices, _ = find_peaks(
        df["corrected_absorbance"], prominence=0.08, distance=25
    )

    plt.figure(figsize=(9, 4.8), dpi=300)
    plt.plot(
        df["wavenumber_cm_1"],
        df["corrected_absorbance"],
        color="#1f4e78",
        lw=1.3,
        label="Baseline-Corrected Absorbance",
    )
    plt.scatter(
        df["wavenumber_cm_1"].iloc[peak_indices],
        df["corrected_absorbance"].iloc[peak_indices],
        color="#c0392b",
        zorder=5,
        label="Detected Peaks",
    )

    for idx in peak_indices:
        wn = df["wavenumber_cm_1"].iloc[idx]
        val = df["corrected_absorbance"].iloc[idx]
        plt.annotate(
            f"{wn:.0f} cm⁻¹",
            xy=(wn, val),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            fontsize=8,
        )

    plt.gca().invert_xaxis()
    plt.xlabel("Wavenumber (cm⁻¹)")
    plt.ylabel("Absorbance (a.u.)")
    plt.title("FTIR Spectrum Baseline Correction and Peak Detection")
    plt.legend(frameon=False)
    plt.tight_layout()
    plt.savefig("ftir_publication_plot.png", dpi=300)
    plt.close()


if __name__ == "__main__":
    main()
