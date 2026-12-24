"""Prepare structured inputs for trained model pipelines."""

import pandas as pd

from .schema import FEATURES, NUMERIC_FEATURES

from .validation import validate_inputs


def prepare_model_input(inputs: dict) -> pd.DataFrame:
    """Construct a single-row model input DataFrame."""

    validate_inputs(inputs)

    row = {
        feature: (
            float(inputs[feature])
            if feature in NUMERIC_FEATURES
            else inputs[feature]
        )
        for feature in FEATURES
    }

    return pd.DataFrame(
        [row],
        columns=FEATURES,
    )
