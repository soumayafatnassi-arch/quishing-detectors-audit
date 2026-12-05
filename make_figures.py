"""Figures 1-4 of the QR paper, drawn from the QR01-QR04 outputs (numbers copied from the summary files)."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = os.environ.get('FIG_OUT', '.')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
GREY, DARK, ACCENT = '#9aa0a6', '#5f6368', '#1a73e8'

# Figure 3: encoder shift (qr02_summary.txt and qr04_summary.txt, 5 folds, mean and SD)
cond = ['Original codes', 'Other mask', 'https:// prefix', 'Error-correction level M', 'Smallest version']
MODELS = [('Pixels, XGBoost', '#257de0', 'o', [0.915, 0.786, 0.803, 0.589, 0.445], [0.008, 0.014, 0.020, 0.084, 0.046]),
          ('Pixels, CNN', '#f47230', 's', [0.912, 0.767, 0.821, 0.598, 0.553], [0.007, 0.018, 0.013, 0.101, 0.121]),
          ('Pixels, CNN trained on mixed encoders', '#00b894', 'D', [0.894, 0.893, 0.892, 0.892, 0.869], [0.007, 0.009, 0.009, 0.013, 0.007])]
fig, ax = plt.subplots(figsize=(7.2, 3.9))
base = list(range(len(cond)))[::-1]
for j, (name, col, mk, m, s) in enumerate(MODELS):
    yy = [b + 0.22 - 0.22 * j for b in base]
    ax.errorbar(m, yy, xerr=s, fmt=mk, color=col, ms=6, elinewidth=1.2, capsize=2.5, label=name)
ax.axvline(0.992, color=DARK, ls='--', lw=1.2)
ax.text(0.985, -0.75, 'URL-text model, every condition: 0.992', color=DARK, ha='right', fontsize=9)
ax.axvline(0.5, color='#bdbdbd', lw=1, ls=':')
ax.text(0.505, len(cond) - 0.5, 'chance', color='#757575', ha='left', fontsize=8)
ax.set_yticks(base, cond)
ax.set_xlim(0.3, 1.02)
ax.set_ylim(-1.05, len(cond) - 0.35)
ax.set_xlabel('AUC on the same test URLs, re-encoded (mean and SD over five folds)')
ax.legend(frameon=False, fontsize=8, loc='lower left', bbox_to_anchor=(0.0, 1.0), ncol=3, handletextpad=0.3, columnspacing=1.0)
fig.tight_layout()
for ext in ('png', 'tif'):
    fig.savefig(os.path.join(OUT, f'Figure3_encoder_shift.{ext}'), dpi=300)

# Figure 4: external test (qr03_summary.txt and qr04_summary.txt, 95% bootstrap CI)
ROWS = ['URL text (character n-grams)', 'Raw URL length, no training', 'Pixels, XGBoost, re-encoded (best case)',
        'Pixels, XGBoost, as found', 'Pixels, CNN, as found', 'Pixels, mixed-encoder CNN, as found']
COLS = [DARK, GREY, '#257de0', '#257de0', '#f47230', '#00b894']
ALL = [(0.919, 0.902, 0.936), (0.826, 0.799, 0.854), (0.720, 0.686, 0.749), (0.569, 0.534, 0.603),
       (0.545, 0.508, 0.580), (0.728, 0.697, 0.759)]
MATCHED = [(0.873, 0.836, 0.905), (0.500, 0.438, 0.555), (0.735, 0.681, 0.785), (0.437, 0.383, 0.493),
           (0.446, 0.389, 0.504), (0.519, 0.462, 0.579)]
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.4), sharey=True)
for ax, vals, lab in [(axes[0], ALL, '(a) all external codes (n = 987)'), (axes[1], MATCHED, '(b) length-matched (n = 386)')]:
    for i, ((m, lo, hi), c) in enumerate(zip(vals[::-1], COLS[::-1])):
        ax.plot([lo, hi], [i, i], color=c, lw=2)
        ax.plot(m, i, 'o', color=c, ms=5.5)
        ax.text(hi + 0.015, i, f'{m:.3f}', va='center', fontsize=8.5)
    ax.axvline(0.5, color='#bdbdbd', lw=1, ls=':')
    ax.set_xlim(0.3, 1.05)
    ax.set_xlabel(lab, fontsize=9)
axes[0].set_yticks(range(len(ROWS)), ROWS[::-1], fontsize=8.5)
fig.supxlabel('External AUC with 95 % bootstrap CI', fontsize=9)
fig.tight_layout()
for ext in ('png', 'tif'):
    fig.savefig(os.path.join(OUT, f'Figure4_external_test.{ext}'), dpi=300)
print('figures written to', OUT)

# Figure 1: URL length by class (decoded_urls.csv written by QR01)
import pandas as pd, numpy as np
src = os.environ.get('DECODED_CSV')
if src:
    D = pd.read_csv(src, keep_default_na=False)
    D = D[D.url.str.len() > 0].drop_duplicates('url')
    L = D.url.str.len()
    fig, ax = plt.subplots(figsize=(7, 3.2))
    bins = np.arange(0, 431, 5)
    ax.hist(L[D.label == 0], bins=bins, color=DARK, alpha=0.75, label=f'benign (n = {(D.label == 0).sum():,}, median {int(L[D.label == 0].median())})')
    ax.hist(L[D.label == 1], bins=bins, color=ACCENT, alpha=0.55, label=f'phishing (n = {(D.label == 1).sum():,}, median {int(L[D.label == 1].median())})')
    ax.set_xlabel('URL length (characters)'); ax.set_ylabel('number of URLs'); ax.legend(frameon=False)
    fig.tight_layout()
    for ext in ('png', 'tif'):
        fig.savefig(os.path.join(OUT, f'Figure1_length_by_class.{ext}'), dpi=300)

# Figure 2: where the pixel model looks (qr04_gain_maps.npz written by QR04)
gm = os.environ.get('GAIN_MAPS')
if gm:
    from matplotlib.colors import LinearSegmentedColormap, PowerNorm
    g = np.load(gm)
    blues = LinearSegmentedColormap.from_list('blues', ['#ffffff', '#cce3fd', '#6aabf1', '#2370cd', '#0e3d7e'])
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.6))
    for ax, key, lab in [(axes[0], 'full', '(a) full analysis set'), (axes[1], 'matched', '(b) length-matched subset')]:
        share = 100 * g[key] / g[key].sum()
        im = ax.imshow(share, cmap=blues, norm=PowerNorm(0.5, vmin=0, vmax=share.max()), interpolation='nearest')
        ax.contour(g['start'].astype(float), levels=[0.5], colors='#202124', linewidths=0.9)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(True); s.set_color('#bdbdbd')
        ax.set_xlabel(lab)
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03).set_label('share of total gain (%)', fontsize=8)
    fig.tight_layout()
    for ext in ('png', 'tif'):
        fig.savefig(os.path.join(OUT, f'Figure2_gain_maps.{ext}'), dpi=300)
