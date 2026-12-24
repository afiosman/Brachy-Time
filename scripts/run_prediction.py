"""Test Brachy-Time prediction using synthetic inputs."""

import sys
from pathlib import Path


# ============================================================
# 1. PROJECT SETUP
# ============================================================

PROJECT_DIRECTORY = Path(__file__).resolve().parents[1]

sys.path.insert(
    0,
    str(PROJECT_DIRECTORY / "src"),
)

from brachytime.schema import (
    NUMERIC_FEATURES,
    CATEGORY_OPTIONS,
)

from brachytime.model_loader import load_model
from brachytime.preprocessing import prepare_model_input
from brachytime.prediction import compare_models

from brachytime.model_registry import (
    MODEL_REGISTRY,
    get_available_models,
)

# ============================================================
# 2. SYNTHETIC TEST INPUTS
# ============================================================

reference_model = load_model("l2")

numeric_medians = (
    reference_model
    .named_steps["preprocessor"]
    .named_transformers_["num"]
    .named_steps["imputer"]
    .statistics_
)

inputs = {
    feature: float(value)
    for feature, value in zip(
        NUMERIC_FEATURES,
        numeric_medians,
    )
}

inputs.update({
    feature: options[0]
    for feature, options in CATEGORY_OPTIONS.items()
})


# ============================================================
# 3. VERIFY INPUT STRUCTURE
# ============================================================

model_input = prepare_model_input(inputs)

print("=" * 70)
print("SYNTHETIC INPUT VERIFICATION")
print("=" * 70)

print("Input shape:", model_input.shape)
print("Number of predictors:", len(inputs))


# ============================================================
# 4. MODEL COMPARISON
# ============================================================

results = compare_models(
    model_keys=list(get_available_models()),
    inputs=inputs,
)

print("\n" + "=" * 70)
print("PREDICTION ENGINE TEST")
print("=" * 70)

for model_key, probability in results.items():

    model_name = MODEL_REGISTRY[model_key].name

    print(
        f"{model_name:<30}: "
        f"{probability:.4f} ({probability:.2%})"
    )

print("\nPrediction engine test completed successfully.")

print(
    "Synthetic software test only. "
    "Not a clinical prediction."
)
