"""Regenerate every figure in the paper from saved checkpoints.

Outputs are written to figures/ as both PNG (300 dpi) and PDF (vector).
"""
from __future__ import annotations

from pathlib import Path

FIGURES_DIR = Path(__file__).parent.parent / "figures"
CHECKPOINTS_DIR = Path(__file__).parent.parent / "checkpoints"


def figure_2_velocity_fields() -> None:
    """Velocity magnitude slices through aneurysm sacs at peak systole."""
    # TODO: load AS-1 and AS-2 checkpoints, plot u-mag on mid-sac plane
    pass


def figure_3_wss_comparison() -> None:
    """Wall shear stress maps: PINN vs OpenFOAM reference."""
    # TODO: surface plots with shared colorbar, side-by-side
    pass


def figure_4_bifurcation_streamlines() -> None:
    """Streamlines through carotid and iliac bifurcations."""
    # TODO: 3D streamline rendering with PyVista
    pass


def main() -> None:
    FIGURES_DIR.mkdir(exist_ok=True)
    figure_2_velocity_fields()
    figure_3_wss_comparison()
    figure_4_bifurcation_streamlines()
    print(f"Figures written to {FIGURES_DIR}")


if __name__ == "__main__":
    main()
