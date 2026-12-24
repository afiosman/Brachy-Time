"""Brachy-Time Streamlit research application."""

import base64
import logging
import sys
from pathlib import Path

import streamlit as st


# ============================================================
# 1. PROJECT SETUP AND IMPORTS
# ============================================================

PROJECT_DIRECTORY = Path(__file__).resolve().parent

LOGO_PATH = PROJECT_DIRECTORY / "assets" / "logo.png"
LOGO_AVAILABLE = LOGO_PATH.is_file()

sys.path.insert(
    0,
    str(PROJECT_DIRECTORY / "src"),
)

from brachytime.model_store import (
    ModelStoreError,
    prepare_streamlit_models,
)

from brachytime.sidebar import render_sidebar

from brachytime.model_registry import (
    MODEL_REGISTRY,
    get_available_models,
)

from brachytime.inference import run_inference


# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Brachy-Time",
    page_icon=str(LOGO_PATH) if LOGO_AVAILABLE else "📅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# 3. APPLICATION STYLING
# ============================================================

st.markdown(
    """
<style>

/* ============================================================
   1. COLOR PALETTE
   ============================================================ */

:root {
    --brachy-navy: #101827;
    --brachy-header-bg: #1B2638;
    --brachy-gold: #E4BD59;
    --brachy-gold-hover: #F0CC75;
    --brachy-white: #FFFFFF;
    --brachy-text: #D5DFEB;
    --brachy-muted: #B5C0D1;
    --brachy-border: #48566A;
}


/* ============================================================
   2. APPLICATION LAYOUT
   ============================================================ */

.block-container {
    padding-top: 3rem;
    padding-bottom: 2rem;
}


/* ============================================================
   3. APPLICATION HEADER
   ============================================================ */

.brachy-header {
    background-color: var(--brachy-header-bg);
    border-radius: 20px;
    padding: 24px 28px;
    text-align: center;
    margin-bottom: 16px;
}

.brachy-title {
    font-size: 36px;
    font-weight: 700;
    color: var(--brachy-white);
    margin-bottom: 10px;
}

.brachy-logo {
    display: inline-block;
    width: 48px;
    height: 48px;
    object-fit: contain;
    vertical-align: middle;
    margin-right: 12px;
    border-radius: 8px;
}

.brachy-title .brachy-accent {
    color: var(--brachy-gold) !important;
}

.brachy-subtitle {
    font-size: 18px;
    color: var(--brachy-text);
    margin-bottom: 18px;
}

.brachy-divider {
    border: 0;
    border-top: 1px solid var(--brachy-border);
    margin: 18px 0;
}

.brachy-affiliation {
    font-size: 15px;
    color: var(--brachy-muted);
}


/* ============================================================
   4. SIDEBAR PREDICTOR GROUPS
   ============================================================ */

[data-testid="stSidebar"] [data-testid="stExpander"] summary p,
[data-testid="stSidebar"] [data-testid="stExpander"] summary svg {
    color: var(--brachy-gold) !important;
}

[data-testid="stSidebar"] [data-testid="stExpander"] summary p {
    font-weight: 600 !important;
}


/* ============================================================
   5. PRIMARY BUTTONS
   ============================================================ */

button[kind="primary"],
button[kind="primary"] p {
    color: var(--brachy-navy) !important;
    font-weight: 600 !important;
}

button[kind="primary"]:not(:disabled):hover {
    background-color: var(--brachy-gold-hover) !important;
}

button[kind="primary"]:disabled {
    opacity: 0.45;
}


/* ============================================================
   6. APPLICATION NAVIGATION TABS
   ============================================================ */

[data-testid="stTab"] {
    min-height: 60px !important;
    padding: 10px 12px !important;
}

[data-testid="stTab"] p {
    font-size: 24px !important;
    font-weight: 700 !important;
}

[data-testid="stTab"][aria-selected="true"] p {
    color: var(--brachy-gold) !important;
}


/* ============================================================
   7. PREDICTION PROBABILITY GRADIENT
   ============================================================ */

.probability-bar {
    position: relative;
    width: 100%;
    height: 24px;
    border-radius: 12px;
    margin-top: 24px;

    background: linear-gradient(
        90deg,
        #3978C0 0%,
        #38A7BB 25%,
        #72BEA0 50%,
        #D4B65E 75%,
        #EAA04A 100%
    );
}

.probability-marker {
    position: absolute;
    top: -5px;
    width: 4px;
    height: 34px;
    background-color: var(--brachy-white);
    border-radius: 3px;
    transform: translateX(-50%);
    box-shadow: 0 0 6px rgba(0, 0, 0, 0.5);
}

.probability-marker::before {
    content: "";
    position: absolute;
    top: -8px;
    left: 50%;
    transform: translateX(-50%);
    border-left: 7px solid transparent;
    border-right: 7px solid transparent;
    border-top: 8px solid var(--brachy-white);
}

.probability-scale {
    display: flex;
    justify-content: space-between;
    margin-top: 12px;
    font-size: 13px;
    font-weight: 500;
    color: var(--brachy-muted);
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# 4. APPLICATION HEADER
# ============================================================

# Embed the local logo in the HTML banner. If the image is
# missing, retain the text header and use a calendar favicon.

logo_markup = ""

if LOGO_AVAILABLE:

    logo_base64 = base64.b64encode(
        LOGO_PATH.read_bytes()
    ).decode("ascii")

    logo_markup = (
        f'<img src="data:image/png;base64,{logo_base64}" '
        'class="brachy-logo" alt="Brachy-Time calendar logo">'
    )

st.markdown(
    '<div class="brachy-header">'
    '<div class="brachy-title">'
    f'{logo_markup}'
    'Brachy-<span class="brachy-accent">Time</span>'
    '</div>'
    '<div class="brachy-subtitle">'
    'Predicting prolonged overall treatment time '
    'in cervical cancer radiotherapy'
    '</div>'
    '<hr class="brachy-divider">'
    '<div class="brachy-affiliation">'
    'Radiation Oncology · Virginia Commonwealth University'
    '</div>'
    '</div>',
    unsafe_allow_html=True,
)

st.warning(
    "**NOT FOR CLINICAL USE — Research prototype**"
)


# ============================================================
# MODEL PREPARATION
# ============================================================

try:
    prepare_streamlit_models()

except ModelStoreError as exc:

    logging.getLogger(__name__).error(
        "Model preparation failed: %s", exc
    )

    st.error(
        "Prediction models are temporarily unavailable. "
        "Please contact technical support."
    )

    st.stop()


# ============================================================
# 5. SIDEBAR - PREDICTOR CONTROLS
# ============================================================

(
    predictor_inputs,
    predictors_complete,
) = render_sidebar()


# ============================================================
# 6. APPLICATION TABS
# ============================================================

instructions_tab, prediction_tab, models_tab = st.tabs([
    "Instructions",
    "Prediction",
    "About the models",
])


# ============================================================
# 7. INSTRUCTIONS
# ============================================================

with instructions_tab:

    st.subheader("About Brachy-Time")

    st.write(
        "Brachy-Time is a machine learning research platform "
        "for estimating the probability of prolonged overall "
        "treatment time in cervical cancer radiotherapy."
    )

    # --------------------------------------------------------
    # Prediction objective
    # --------------------------------------------------------

    st.subheader("Prediction objective")

    st.write(
        "Estimate the probability that overall treatment "
        "time exceeds 50 days."
    )

    # --------------------------------------------------------
    # User instructions
    # --------------------------------------------------------

    st.subheader("How to use")

    st.markdown(
        """
1. Complete the predictors in the left sidebar using hypothetical inputs.
2. Open the **Prediction** tab.
3. Select a machine learning model.
4. Click **Generate prediction**.
5. Review the predicted probability and prediction summary.
"""
    )

    st.info(
        "External validation is pending. "
        "No clinical decision threshold has been established. "
        "Use hypothetical inputs only. "
        "Do not enter identifiable patient information."
    )


# ============================================================
# 8. PREDICTION INTERFACE
# ============================================================

with prediction_tab:

    st.subheader("Prediction")

    # --------------------------------------------------------
    # Model selection
    # --------------------------------------------------------

    available_models = get_available_models()

    selected_model = st.selectbox(
        "Machine learning model",
        options=list(available_models),
        format_func=lambda key: available_models[key].name,
        index=None,
        placeholder="Select ML model",
        key="selected_model",
    )

    # --------------------------------------------------------
    # Prediction session state
    # --------------------------------------------------------

    current_request = {
        "model_key": selected_model,
        "inputs": dict(predictor_inputs),
    }

    # Clear previous results when the selected model
    # or any predictor value changes.

    if (
        st.session_state.get("prediction_request")
        != current_request
    ):

        st.session_state.pop(
            "prediction_results",
            None,
        )

        st.session_state.pop(
            "prediction_request",
            None,
        )

    # --------------------------------------------------------
    # Prediction execution
    # --------------------------------------------------------

    generate_prediction = st.button(
        "Generate prediction",
        type="primary",
        width="stretch",
        disabled=(
            selected_model is None
            or not predictors_complete
        ),
        key="generate_prediction_button",
    )

    if generate_prediction:

        try:

            with st.spinner(
                "Calculating model prediction..."
            ):

                results = run_inference(
                    model_keys=[selected_model],
                    inputs=predictor_inputs,
                )

            st.session_state["prediction_results"] = results

            st.session_state["prediction_request"] = current_request

        except Exception:

            st.session_state.pop(
                "prediction_results",
                None,
            )

            st.session_state.pop(
                "prediction_request",
                None,
            )

            st.error(
                "Prediction could not be completed. "
                "Please check the model inference environment."
            )

    # --------------------------------------------------------
    # Prediction results
    # --------------------------------------------------------

    st.divider()

    st.subheader("Prediction results")

    results = st.session_state.get(
        "prediction_results",
        {},
    )

    probability = None

    if selected_model is not None:

        probability = results.get(selected_model)

        model_name = MODEL_REGISTRY[selected_model].name

        with st.container(border=True):

            st.metric(
                label=model_name,
                value=(
                    f"{probability:.1%}"
                    if probability is not None
                    else "—"
                ),
            )

            # ------------------------------------------------
            # Probability gradient
            # ------------------------------------------------

            if probability is not None:

                percentage = float(probability) * 100

                st.markdown(
                    f'<div class="probability-bar" '
                    f'role="meter" '
                    f'aria-label="Probability of OTT greater than 50 days" '
                    f'aria-valuemin="0" '
                    f'aria-valuemax="100" '
                    f'aria-valuenow="{percentage:.1f}">'
                    f'<div class="probability-marker" '
                    f'style="left: {percentage:.2f}%;">'
                    '</div>'
                    '</div>'
                    '<div class="probability-scale">'
                    '<span>0%</span>'
                    '<span>25%</span>'
                    '<span>50%</span>'
                    '<span>75%</span>'
                    '<span>100%</span>'
                    '</div>',
                    unsafe_allow_html=True,
                )

            st.caption(
                "Predicted probability of OTT > 50 days"
            )

    # --------------------------------------------------------
    # Prediction summary
    # --------------------------------------------------------

    if probability is not None:

        probability = float(probability)

        st.subheader("Prediction summary")

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):

                st.metric(
                    label="OTT ≤ 50 days",
                    value=f"{1.0 - probability:.1%}",
                )

        with col2:

            with st.container(border=True):

                st.metric(
                    label="OTT > 50 days",
                    value=f"{probability:.1%}",
                )

        st.markdown(
            f"Based on the **{len(predictor_inputs)} supplied "
            f"predictors**, the **{model_name}** model "
            f"estimates a **{probability:.1%} probability** "
            "of prolonged overall treatment time "
            "exceeding 50 days."
        )

    # --------------------------------------------------------
    # Prediction status
    # --------------------------------------------------------

    if probability is not None:

        st.success(
            "Prediction completed successfully."
        )

    elif selected_model is None:

        st.info(
            "Select a machine learning model."
        )

    elif not predictors_complete:

        st.info(
            "Complete all predictors in the left sidebar."
        )

    elif not generate_prediction:

        st.info(
            "Click Generate prediction to calculate "
            "the predicted probability."
        )

    st.caption(
        "Research prototype. External validation pending. "
        "No clinical decision threshold established."
    )


# ============================================================
# 9. MODEL INFORMATION
# ============================================================

with models_tab:

    st.subheader("Model development")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Development cohort",
        97,
    )

    col2.metric(
        "Predictors",
        28,
    )

    col3.metric(
        "Models evaluated",
        7,
    )

    # --------------------------------------------------------
    # Prediction outcome
    # --------------------------------------------------------

    st.subheader("Prediction outcome")

    st.markdown(
        """
- **Class 0:** Overall treatment time ≤ 50 days.
- **Class 1:** Overall treatment time > 50 days.
"""
    )

    # --------------------------------------------------------
    # Model registry
    # --------------------------------------------------------

    st.subheader("Machine learning models")

    model_information = []

    for specification in MODEL_REGISTRY.values():

        model_information.append({

            "Model": specification.name,

            "Principal candidate": (
                "Yes"
                if specification.principal_candidate
                else "No"
            ),

            "Artifact status": (
                "Available"
                if specification.available
                else "Pending export"
            ),
        })

    st.dataframe(
        model_information,
        hide_index=True,
        width="stretch",
    )

    # --------------------------------------------------------
    # Validation methodology
    # --------------------------------------------------------

    st.subheader("Validation framework")

    st.write(
        "Repeated stratified nested cross-validation "
        "with five outer folds, ten repetitions, "
        "and four inner folds."
    )

    # --------------------------------------------------------
    # Research limitations
    # --------------------------------------------------------

    st.subheader("Research limitations")

    st.markdown(
        """
- The models were developed using a single-institution cohort.
- External validation remains pending.
- No clinical decision threshold has been established.
- Prediction probabilities should not be interpreted as
  clinically validated risk estimates.
"""
    )

    st.info(
        "Brachy-Time is intended for research and "
        "methodological evaluation, not clinical decision-making."
    )
