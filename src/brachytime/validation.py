"""Validate structured predictor inputs."""

import math
from numbers import Real, Integral

from .schema import (
    FEATURES,
    NUMERIC_FEATURES,
    CATEGORY_OPTIONS,
)


def validate_inputs(inputs: dict) -> None:
    """Validate predictor names, types and categorical codes."""

    missing = set(FEATURES) - set(inputs)
    unexpected = set(inputs) - set(FEATURES)

    if missing:
        raise ValueError(
            f"Missing predictors: {sorted(missing)}"
        )

    if unexpected:
        raise ValueError(
            f"Unexpected predictors: {sorted(unexpected)}"
        )

    # Numerical predictors
    for feature in NUMERIC_FEATURES:

        value = inputs[feature]

        if isinstance(value, bool) or not isinstance(value, Real):
            raise ValueError(
                f"{feature} must be numerical."
            )

        if not math.isfinite(value):
            raise ValueError(
                f"{feature} must be finite."
            )

    # Categorical predictors
    for feature, options in CATEGORY_OPTIONS.items():

        value = inputs[feature]

        if isinstance(options[0], str):
            valid_type = isinstance(value, str)
        else:
            valid_type = (
                isinstance(value, Integral)
                and not isinstance(value, bool)
            )

        if not valid_type or value not in options:
            raise ValueError(
                f"Invalid value for {feature}: {value!r}. "
                f"Expected one of {options}."
            )
