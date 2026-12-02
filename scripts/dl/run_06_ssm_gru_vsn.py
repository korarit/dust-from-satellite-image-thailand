"""
Sub-Pipeline 06: Cloud-Gated Selective-SSM / GRU + VSN
(Static/Dynamic VSN + Pure-PyTorch Selective State-Space Blocks + Residual GRU + Static FiLM)
Next-Gen v2 Pipeline — Colab GPU Ready

Default Mode: Single 24h (pass --include-day-night to also train Day/Night split)
Default Loss: Pinball Multi-Quantile [P10, P50, P90] | Override with --loss tweedie or --loss hybrid

Usage (Google Colab):
  python scripts/dl/run_06_ssm_gru_vsn.py \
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

from src.models.dl.trainer import run_v2_subpipeline_cli


def main() -> None:
    run_v2_subpipeline_cli("ssm_gru_vsn")


if __name__ == "__main__":
    main()
