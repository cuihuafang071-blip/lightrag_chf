#!/usr/bin/env bash

set -euo pipefail

fail() {
  printf '%s=FAIL\n' "$1"
  exit 2
}

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
project_root="$(cd "${script_dir}/../.." && pwd -P)"
current_dir="$(pwd -P)"

if [[ "${current_dir}" != "${project_root}" ]] || [[ "${project_root##*/}" != "LightRAG" ]]; then
  fail "LIGHTRAG_ROOT_CHECK"
fi
printf 'LIGHTRAG_ROOT_CHECK=PASS\n'

if ! command -v python3 >/dev/null 2>&1; then
  fail "PYTHON3_CHECK"
fi
printf 'PYTHON3_CHECK=PRESENT\n'

if ! python3 -c 'import certifi; assert certifi.where()' >/dev/null 2>&1; then
  fail "CERTIFI_CHECK"
fi
printf 'CERTIFI_CHECK=PASS\n'

required_environment_names=(
  GENERATION_MODEL_CANDIDATES
  GENERATION_MODEL_PROVIDER
  GENERATION_MODEL_PRICE_CNY_JSON
  GENERATION_MODEL_MAX_BUDGET_USD
  SILICONFLOW_API_KEY
  SILICONFLOW_BASE_URL
)

for environment_name in "${required_environment_names[@]}"; do
  if [[ -z "${!environment_name:-}" ]]; then
    fail "ENVIRONMENT_CHECK"
  fi
done
printf 'ENVIRONMENT_CHECK=PRESENT\n'

python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v6.py

