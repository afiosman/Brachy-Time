"""Probability prediction using trained model pipelines."""

import math

from .config import POSITIVE_CLASS
from .model_loader import load_model
from .preprocessing import prepare_model_input


def predict_probability(
    model_key: str,
    inputs: dict,
) -> float:
    """Predict the probability of OTT exceeding 50 days."""

    model = load_model(model_key)

    model_input = prepare_model_input(inputs)

    positive_index = list(model.classes_).index(
        POSITIVE_CLASS
    )

    probability = float(
        model.predict_proba(model_input)[0, positive_index]
    )

    if not math.isfinite(probability) or not 0 <= probability <= 1:
        raise ValueError("Invalid predicted probability.")

    return probability


def compare_models(
    model_keys: list[str],
    inputs: dict,
) -> dict[str, float]:
    """Calculate probabilities from multiple selected models."""

    return {
        key: predict_probability(key, inputs)
        for key in model_keys
    }
