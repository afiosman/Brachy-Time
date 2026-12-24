"""Interactive predictor controls for Brachy-Time."""

import streamlit as st

from .schema import FEATURES, FEATURE_GROUPS

from .feature_definitions import (
    FEATURE_LABELS,
    CATEGORY_LABELS,
    NUMERIC_CONTROLS,
    BMI_LABELS,
)

from .config import APP_VERSION


# ============================================================
# 1. INDIVIDUAL PREDICTOR CONTROL
# ============================================================

def render_predictor(feature: str):
    """Render the appropriate input widget for a predictor."""

    label = FEATURE_LABELS[feature]
    key = f"predictor_{feature}"

    # --------------------------------------------------------
    # BMI category
    # --------------------------------------------------------

    if feature == "bmi":

        return st.selectbox(
            label,
            options=list(BMI_LABELS),
            format_func=BMI_LABELS.__getitem__,
            index=None,
            placeholder="Select BMI category",
            key=key,
        )

    # --------------------------------------------------------
    # Numerical predictors
    # --------------------------------------------------------

    if feature in NUMERIC_CONTROLS:

        settings = NUMERIC_CONTROLS[feature].copy()

        control = settings.pop("control")

        if control == "slider":

            return st.slider(
                label,
                **settings,
                key=key,
            )

        return st.number_input(
            label,
            **settings,
            key=key,
        )

    # --------------------------------------------------------
    # Preferred language
    # --------------------------------------------------------

    if feature == "language":

        language_labels = {
            1: "English",
            2: "Spanish",
            3: "Other",
        }

        selected_language = st.radio(
            label,
            options=list(language_labels),
            format_func=language_labels.__getitem__,
            index=None,
            horizontal=True,
            key=key,
        )

        if selected_language == 3:

            st.warning(
                "Other languages are not supported "
                "by the current fitted models."
            )

            return None

        return selected_language

    # --------------------------------------------------------
    # Categorical predictors
    # --------------------------------------------------------

    labels = CATEGORY_LABELS[feature]

    if feature in ("diabetes", "htn"):

        return st.radio(
            label,
            options=list(labels),
            format_func=labels.__getitem__,
            index=None,
            horizontal=True,
            key=key,
        )

    return st.selectbox(
        label,
        options=list(labels),
        format_func=labels.__getitem__,
        index=None,
        placeholder="Select an option",
        key=key,
    )


# ============================================================
# 2. SIDEBAR
# ============================================================

def render_sidebar() -> tuple[dict, bool]:
    """Render predictor controls and developer information."""

    inputs = {}

    with st.sidebar:

        st.header("Predictors")

        st.caption(
            "Numerical defaults represent "
            "development-cohort medians."
        )

        # ----------------------------------------------------
        # Predictor groups
        # ----------------------------------------------------

        for group_name, features in FEATURE_GROUPS.items():

            with st.expander(
                group_name,
                expanded=(group_name == "Demographics"),
            ):

                for feature in features:

                    inputs[feature] = render_predictor(feature)

        # ----------------------------------------------------
        # Input completion
        # ----------------------------------------------------

        completed = sum(
            value is not None
            for value in inputs.values()
        )

        total_features = len(FEATURES)

        predictors_complete = (
            completed == total_features
        )

        st.divider()

        st.caption(
            f"{completed} of {total_features} "
            "predictors completed"
        )

        st.progress(completed / total_features)

        # ----------------------------------------------------
        # Predictor confirmation
        # ----------------------------------------------------

        confirm_predictors = st.button(
            "Confirm predictors",
            type="primary",
            width="stretch",
            disabled=not predictors_complete,
            key="confirm_predictors_button",
        )

        if confirm_predictors:

            st.success(
                "All predictors completed. "
                "Go to the Prediction tab to select "
                "an ML model and generate a prediction."
            )

        elif predictors_complete:

            st.caption(
                "All predictors are ready. "
                "Continue to the Prediction tab."
            )

        st.caption(
            "Research prototype · Not for clinical use"
        )

        # ----------------------------------------------------
        # Developer information
        # ----------------------------------------------------

        st.divider()

        st.caption("Developed by")

        st.markdown("**Alexander F. I. Osman**")

        st.caption(
            "Radiation Oncology · VCU School of Medicine"
        )

        st.caption("Technical support")

        st.markdown(
            "[osmanaf@vcu.edu](mailto:osmanaf@vcu.edu)"
        )

        st.divider()

        st.caption(
            f"Version {APP_VERSION} · Research use only"
        )

    return inputs, predictors_complete
