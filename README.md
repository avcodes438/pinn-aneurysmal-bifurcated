# PINN Hemodynamics — Aneurysmal & Bifurcated Vessels

> Reproducibility code for: *Functional and Ethical Modeling of Non-Newtonian Hemodynamics in Aneurysmal and Bifurcated Vessels Using Physics-Informed Neural Networks* — Scientific Culture, October 2025.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Paper](https://img.shields.io/badge/paper-Scientific%20Culture-blue)](#citation)

## Paper summary

This work addresses two long-standing limitations of classical CFD-based vascular hemodynamics: (1) the assumption of Newtonian rheology, which misrepresents wall shear stress in low-shear regions characteristic of aneurysmal sacs and bifurcation apex zones, and (2) the computational cost and meshing burden that prevent CFD from being usable at the bedside. We use a physics-informed neural network with a Carreau–Yasuda constitutive law to recover velocity, pressure, and wall shear stress fields directly from the governing equations and patient-specific geometry, without a volumetric mesh.

The paper additionally raises the ethical considerations of using approximate, ML-based hemodynamic models in clinical decision support — in particular the need to quantify and communicate uncertainty in regions where the solver is data-sparse.

## Status

**This repository does not currently reproduce the paper.** It holds the case definitions and
entry-point scripts; the configs, notebooks, geometries, and trained checkpoints are not
released here.

| Component | State |
|---|---|
| Case list and validation table (below) | Documented |
| `scripts/run_all_experiments.sh`, `scripts/generate_figures.py` | Entry points only |
| Per-case YAML configs | Not present |
| Figure notebooks | Not present |
| Geometries and inlet waveforms | Not present |
| Trained checkpoints | Not released |

The core PINN implementation lives in [VascuPINN](https://github.com/avcodes438/vascupinn) —
itself a reference implementation, not the code that produced the published results.

```
pinn-aneurysmal-bifurcated/
├── configs/              # (empty)
├── experiments/          # (empty)
├── notebooks/            # (empty)
├── figures/              # (empty)
└── scripts/
    ├── run_all_experiments.sh
    └── generate_figures.py
```

## Cases included

| Case ID | Geometry | Source | Reynolds | Womersley |
|---------|----------|--------|----------|-----------|
| AS-1    | Saccular intracranial aneurysm | Aneurisk C0035 | 350 | 4.2 |
| AS-2    | Saccular intracranial aneurysm | Aneurisk C0067 | 320 | 4.0 |
| AF-1    | Fusiform abdominal aortic aneurysm | Synthetic | 1100 | 12.5 |
| BF-1    | Carotid bifurcation | Vascular Model Repository 0006 | 400 | 4.5 |
| BF-2    | Iliac bifurcation | Synthetic | 800 | 9.0 |

## Validation

For each case the trained PINN is compared against a reference Newtonian CFD solution (OpenFOAM)
at the same boundary conditions. Reported metrics: relative L2 error on velocity, peak-systolic
and time-averaged WSS error, and timing. See the paper for the results; the comparison harness
is not included in this repository.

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
