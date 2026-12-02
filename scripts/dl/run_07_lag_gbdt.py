"""
Sub-Pipeline 07: 48h Causal Lag-Enriched GBDT (XGBoost + LightGBM Tweedie/L1)
Next-Gen v2 Pipeline — Tree-Family Counterpart for Hybrid DL + GBDT Stacking

Default Mode: Single 24h (pass --include-day-night to also train Day/Night split)
Zero Leakage: Strictly causal 48h satellite/weather lags & rolling stats (ZERO target history).

Usage (Google Colab):
  python scripts/dl/run_07_lag_gbdt.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25 \
      --providers Air4Thai \
      --feature-sets pure_satellite,full \
      --cv 3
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

from src.models.lag_gbdt import run_lag_gbdt_cli


def main() -> None:
    run_lag_gbdt_cli()


if __name__ == "__main__":
    main()
