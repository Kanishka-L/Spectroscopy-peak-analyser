# Spectroscopy Peak Analyzer

![FTIR Spectrum Peak Detection](ftir_publication_plot.png)

An automated Python pipeline for processing FTIR and UV-Vis spectrophotometry data, performing baseline correction, identifying characteristic absorption peaks, and generating publication-ready plots.

## Features
- **Data Ingestion:** Parses spectral data using `pandas` and `numpy`.
- **Signal Processing:** Applies baseline correction and peak prominence filtering via `scipy.signal`.
- **Visualization:** Exports high-resolution annotated spectra using `matplotlib`.

## Installation & Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
