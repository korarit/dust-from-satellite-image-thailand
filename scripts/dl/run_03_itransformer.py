"""
Sub-Pipeline 03: iTransformer (Inverted Variate-Token Transformer for 48h Satellite IR)
Day / Night Split (+ Single 24h Baseline) — Colab GPU Ready

Specification: ai-docs/dl-arc/03_itransformer_variate_ir.md
Default Loss:  Tweedie Deviance (p=1.3) | Override with --loss hybrid or --loss pinball

Usage (Google Colab):
  python scripts/dl/run_03_itransformer.py \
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

from src.models.dl.trainer import run_subpipeline_cli


def main() -> None:
    run_subpipeline_cli("itransformer")


if __name__ == "__main__":
    main()
