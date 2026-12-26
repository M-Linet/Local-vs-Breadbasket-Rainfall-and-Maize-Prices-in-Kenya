#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/src"
python3 build_rainfall.py
python3 build_panel.py
python3 local_projections.py
python3 robustness.py
python3 make_figure.py
python3 diagnose_placebo.py
python3 final_analysis.py
python3 make_final_figure.py
