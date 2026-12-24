"""Registry of prediction models available in Brachy-Time."""

from dataclasses import dataclass
from pathlib import Path

from .config import MODEL_DIRECTORY


# ============================================================
# 1. MODEL SPECIFICATION
# ============================================================

@dataclass(frozen=True)
class ModelSpec:

    key: str
    name: str
    filename: str | None
    principal_candidate: bool = False

    @property
    def path(self) -> Path | None:

        if self.filename is None:
            return None

        return MODEL_DIRECTORY / self.filename

    @property
    def available(self) -> bool:

        return (
            self.path is not None
            and self.path.is_file()
        )


# ============================================================
# 2. MODEL REGISTRY
# ============================================================

MODEL_REGISTRY = {

    # --------------------------------------------------------
    # Principal candidate models
    # --------------------------------------------------------

    "l2": ModelSpec(
        key="l2",
        name="L2 Logistic Regression",
        filename="final_L2_logistic_pipeline.joblib",
        principal_candidate=True,
    ),

    "rf": ModelSpec(
        key="rf",
        name="Random Forest",
        filename="final_random_forest_pipeline.joblib",
        principal_candidate=True,
    ),

    "svm": ModelSpec(
        key="svm",
        name="Support Vector Machine",
        filename="final_svm_pipeline.joblib",
        principal_candidate=True,
    ),

    # --------------------------------------------------------
    # Additional research models
    # --------------------------------------------------------

    "lasso": ModelSpec(
        key="lasso",
        name="LASSO Logistic Regression",
        filename="final_lasso_pipeline.joblib",
    ),

    "elastic_net": ModelSpec(
        key="elastic_net",
        name="Elastic Net Logistic Regression",
        filename="final_elastic_net_pipeline.joblib",
    ),

    "xgboost": ModelSpec(
        key="xgboost",
        name="XGBoost",
        filename="final_xgboost_pipeline.joblib",
    ),

    "mlp": ModelSpec(
        key="mlp",
        name="Multilayer Perceptron",
        filename="final_mlp_pipeline.joblib",
    ),
}


# ============================================================
# 3. MODEL AVAILABILITY
# ============================================================

def get_available_models() -> dict[str, ModelSpec]:
    """Return configured models with existing artifacts."""

    return {
        key: spec
        for key, spec in MODEL_REGISTRY.items()
        if spec.available
    }
