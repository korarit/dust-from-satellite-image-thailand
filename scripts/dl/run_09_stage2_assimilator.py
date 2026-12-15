"""
Sub-Pipeline 09: Stage-2 Topography-Aware Ground-Station Residual GNN / Cross-Attention
(Inductive Log-Space Residual + Non-Crossing Multi-Quantile [P10, P50, P90] + Prior Sink + ONNX + CQR)

Trains on top of Stage-1 OOF/OOT priors (supporting `p10`, `p50`, `p90` models or point-only
models via center-shifted quantile blending) and causal neighbor Air4Thai residuals constrained by:
  - Self & co-located station exclusion (`--min-excl-km 3.0`)
  - DEM mountain ridge barrier prominence (`h_barrier`) from `thailand_2km_master_grid.parquet`
  - BLH-normalized elevation decoupling (`|delta_elev| / max(blh, 100)`)
  - Upwind-downwind alignment along 10m wind vectors
  - Learnable Prior Sink Token + Station Dropout (`--station-dropout`) for safe fallback

Colab Usage Example (after Stage-1 outputs_v4 finish):
  !python scripts/dl/run_09_stage2_assimilator.py \\
      --dir-data /content/drive/MyDrive/dust_project/data \\
      --dir-output /content/drive/MyDrive/dust_project/outputs_v4 \\
      --matrix /content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched.parquet \\
      --feature-sets full_ecmwf \\
      --skip-single-24h
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Early intercept for --dir-data / --dir-output BEFORE importing src.config.paths
for _i, _arg in enumerate(sys.argv):
    if _arg in ("--dir-data", "--data-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_DATA_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-data=", "--data-dir=")):
        os.environ["DUST_DATA_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())
    elif _arg in ("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-output=", "--output-dir=", "--dir-outputs=", "--outputs-dir=")):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())

from src.models.dl.stage2_assimilator import run_stage2_cli


def main() -> None:
    run_stage2_cli()


if __name__ == "__main__":
    main()
