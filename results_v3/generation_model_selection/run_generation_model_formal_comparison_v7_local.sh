#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f "pyproject.toml" || ! -d "results_v3/generation_model_selection" ]]; then
  echo "FAIL"
  exit 1
fi
echo "PASS"

if command -v python3 >/dev/null 2>&1; then
  echo "PASS"
else
  echo "FAIL"
  exit 1
fi

if python3 -c 'import certifi' >/dev/null 2>&1; then
  echo "PASS"
else
  echo "FAIL"
  exit 1
fi

required_environment=(
  GENERATION_MODEL_CANDIDATES
  GENERATION_MODEL_PROVIDER
  GENERATION_MODEL_PRICE_CNY_JSON
  GENERATION_MODEL_MAX_BUDGET_USD
  SILICONFLOW_API_KEY
  SILICONFLOW_BASE_URL
)

for variable_name in "${required_environment[@]}"; do
  if [[ -n "${!variable_name:-}" ]]; then
    echo "PRESENT"
  else
    echo "FAIL"
    exit 1
  fi
done

python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v7.py
