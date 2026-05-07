# PINN Hemodynamics — Aneurysmal & Bifurcated Vessels

> Reproducibility code for: *Functional and Ethical Modeling of Non-Newtonian Hemodynamics in Aneurysmal and Bifurcated Vessels Using Physics-Informed Neural Networks* — Scientific Culture, October 2025.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Paper](https://img.shields.io/badge/paper-Scientific%20Culture-blue)](#citation)

## Paper summary

This work addresses two long-standing limitations of classical CFD-based vascular hemodynamics: (1) the assumption of Newtonian rheology, which misrepresents wall shear stress in low-shear regions characteristic of aneurysmal sacs and bifurcation apex zones, and (2) the computational cost and meshing burden that prevent CFD from being usable at the bedside. We use a physics-informed neural network with a Carreau–Yasuda constitutive law to recover velocity, pressure, and wall shear stress fields directly from the governing equations and patient-specific geometry, without a volumetric mesh.

The paper additionally raises the ethical considerations of using approximate, ML-based hemodynamic models in clinical decision support — in particular the need to quantify and communicate uncertainty in regions where the solver is data-sparse.

## What this repository contains

This repository contains the configuration files, training scripts, and analysis notebooks needed to reproduce the figures and quantitative results in the paper. The core PINN implementation lives in [VascuPINN](https://github.com/avcodes438/vascupinn) and is included here as a Git submodule.

```
pinn-aneurysmal-bifurcated/
├── configs/              # YAML configs per geometry case
├── experiments/          # Geometry inputs and inlet waveforms
├── notebooks/
│   ├── figure_2_velocity_fields.ipynb
│   ├── figure_3_wss_comparison.ipynb
│   ├── figure_4_bifurcation_streamlines.ipynb
│   └── table_1_validation_metrics.ipynb
├── figures/              # Generated figures (gitignored)
├── scripts/
│   ├── run_all_experiments.sh
│   └── generate_figures.py
└── vascupinn/            # Git submodule → core implementation
```

## Reproducing the results

```bash
git clone --recurse-submodules https://github.com/avcodes438/pinn-aneurysmal-bifurcated.git
cd pinn-aneurysmal-bifurcated

python -m venv .venv && source .venv/bin/activate
pip install -r vascupinn/requirements.txt
pip install -r requirements.txt

# Run all paper experiments (≈ 18 h on a single A100, ≈ 36 h on a 3090)
bash scripts/run_all_experiments.sh

# Regenerate figures from saved checkpoints
python scripts/generate_figures.py
```

Trained checkpoints used in the paper are released separately on Zenodo — see `data/CHECKPOINTS.md` for download instructions.

## Cases included

| Case ID | Geometry | Source | Reynolds | Womersley |
|---------|----------|--------|----------|-----------|
| AS-1    | Saccular intracranial aneurysm | Aneurisk C0035 | 350 | 4.2 |
| AS-2    | Saccular intracranial aneurysm | Aneurisk C0067 | 320 | 4.0 |
| AF-1    | Fusiform abdominal aortic aneurysm | Synthetic | 1100 | 12.5 |
| BF-1    | Carotid bifurcation | Vascular Model Repository 0006 | 400 | 4.5 |
| BF-2    | Iliac bifurcation | Synthetic | 800 | 9.0 |

## Validation

For each case the trained PINN is compared against a reference Newtonian CFD solution (OpenFOAM) at the same boundary conditions. Reported metrics: relative L2 error on velocity, peak-systolic and time-averaged WSS error, and timing.

## Citation

```bibtex
@article{vaghela2025aneurysmal,
  title   = {Functional and Ethical Modeling of Non-Newtonian Hemodynamics in Aneurysmal and Bifurcated Vessels Using Physics-Informed Neural Networks},
  author  = {Vaghela, Aaryasinh},
  journal = {Scientific Culture},
  year    = {2025},
  month   = {10}
}
```

## License

MIT — see [LICENSE](LICENSE).

## Contact

Aaryasinh Vaghela — aaryasinh.vaghela@gmail.com
