"""Load and verify trained Brachy-Time models."""

from importlib.metadata import version

from .model_registry import MODEL_REGISTRY
from .schema import FEATURES


# ============================================================
# 1. LEGACY MODEL ENVIRONMENT
# ============================================================

LEGACY_DEPENDENCIES = {
    "scikit-learn": "1.2.1",
    "numpy": "1.26.4",
    "pandas": "2.2.2",
    "scipy": "1.15.3",
    "joblib": "1.2.0",
}


def check_model_environment() -> None:
    """Verify compatibility with the original model environment."""

    for package, expected_version in LEGACY_DEPENDENCIES.items():

        installed_version = version(package)

        if installed_version != expected_version:
            raise RuntimeError(
                f"Incompatible {package} version: "
                f"{installed_version}. "
                f"Expected {expected_version}."
            )


# ============================================================
# 2. MODEL STRUCTURE VALIDATION
# ============================================================

def validate_model(model) -> None:
    """Verify the model's expected features and output classes."""

    if not hasattr(model, "feature_names_in_"):
        raise ValueError("Model feature names are missing.")

    if tuple(model.feature_names_in_) != FEATURES:
        raise ValueError("Model feature schema mismatch.")

    if tuple(model.classes_) != (0, 1):
        raise ValueError("Unexpected model output classes.")

    if not hasattr(model, "predict_proba"):
        raise ValueError(
            "Model does not support probability prediction."
        )


# ============================================================
# 3. MODEL LOADING
# ============================================================

def load_model(model_key: str):
    """Load a trusted, locally stored model pipeline."""

    if model_key not in MODEL_REGISTRY:
        raise ValueError(f"Unknown model: {model_key}")

    specification = MODEL_REGISTRY[model_key]

    if not specification.available:
        raise FileNotFoundError(
            f"Model unavailable: {specification.name}"
        )

    check_model_environment()

    import joblib

    model = joblib.load(specification.path)

    validate_model(model)

    return model
