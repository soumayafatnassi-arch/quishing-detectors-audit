# What do image-based quishing detectors learn?

Code and derived data for the paper

> S. Fatnassi, *What do image-based quishing detectors learn? URL length, lexical shortcuts and fragility to the QR encoder* (under review).

The study audits detectors that classify QR codes as phishing or benign from the image alone. On the public benchmark of Trad and Chehab, every decodable code re-encodes into exactly the same pixel matrix, the pixel models mostly read the URL length and the first characters of the URL, and they fail when the encoder settings change or the codes come from another source. A character n-gram model on the decoded URL is more accurate and far more stable.

## Contents

| Path | What it holds |
| --- | --- |
| `notebooks/QR01_audit_length_baselines.ipynb` | Decoding and exact re-encoding of the reference codes, URL-length baselines, length-matched subset, lexical cues |
| `notebooks/QR02_encoder_shift_evasion.ipynb` | URL-text model, re-encoding of the test URLs under four encoder settings, evasion test |
| `notebooks/QR03_external_test_2025.ipynb` | Test on the independent 2025 Mendeley dataset, with bootstrap confidence intervals |
| `notebooks/QR04_cnn_mechanism_confidence.ipynb` | Confidence intervals and paired comparisons, module-to-codeword map and occlusion test, CNN (plain and mixed-encoder), external length-matched subset |
| `results/` | The summary file written by each notebook; every number in the paper can be checked against these |
| `data/decoded_urls.csv` | Index, label (1 = phishing) and decoded URL of each of the 9,987 reference codes; empty URL = not decodable |
| `figures/make_figures.py` | Draws Figures 1 to 4 from the notebook outputs |

## Data

The notebooks download or read the two public datasets; neither is redistributed here.

* Reference dataset: F. Trad, A. Chehab, GitHub repository *Detecting-Quishing-Attacks-with-Machine-Learning-Techniques-Through-QR-Code-Analysis* (cloned automatically by QR01).
* External dataset: S. Galadima, *Dataset of 1000 Images of Malicious and Benign QR codes 2025*, Mendeley Data, V1, https://doi.org/10.17632/cmhh7744sp.1. Download the zip and place it in the `QR_quishing` working folder before running QR03 and QR04.

## How to run

Everything runs on a CPU; no GPU is needed.

1. Open the notebooks in Google Colab (or locally with Python 3.11 or later and `pip install -r requirements.txt`).
2. Run them in order, QR01 to QR04. Each one writes its outputs to a `QR_quishing` folder (on Google Drive in Colab, or the folder given by the `QR_OUT` environment variable locally) and the next one reads them.
3. QR01 to QR03 take several minutes each; QR04 takes about one hour on a two-core CPU because it trains the CNNs. QR04 saves its progress and resumes if interrupted.

## Safety notes

* The reference arrays are distributed as Python pickle files, which can execute code when loaded. The notebooks read them with a restricted unpickler that accepts NumPy arrays only.
* `data/decoded_urls.csv` contains real phishing URLs. They are provided as text for research only. Do not open them in a browser.
* Archives are extracted with checks that reject absolute paths and path traversal.

## Licence

The code is released under the MIT licence (see `LICENSE`). The datasets remain under the terms set by their authors.
