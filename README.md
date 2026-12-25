# Brachy-Time

<p align="center"><img src="assets/logo.png" alt="Brachy-Time calendar logo" width="96"></p>

**Machine learning research prototype for estimating the probability of prolonged overall treatment time in cervical cancer radiotherapy.**

Developer: Alexander F. I. Osman · Radiation Oncology, Virginia Commonwealth University School of Medicine

Technical contact: [osmanaf@vcu.edu](mailto:osmanaf@vcu.edu)

Software version: 0.1.0 (development release)

> **Research use only — NOT FOR CLINICAL USE.** External validation is pending. No clinical decision threshold has been established. Use hypothetical inputs only; do not enter identifiable patient information. This application is not a clinical decision support tool and does not estimate an exact treatment duration.

## Application Access

[Launch Brachy-Time](https://brachy-time.streamlit.app/)

Application access is separate from source-code access.

Use hypothetical inputs only. Do not enter identifiable
patient information.

**Research use only — NOT FOR CLINICAL USE.**

## Overview

Brachy-Time provides an interactive Streamlit interface for research exploration of a binary prediction outcome:

- **Class 0:** overall treatment time (OTT) ≤ 50 days.
- **Class 1:** OTT > 50 days.

The application accepts 28 predefined predictors through an interactive sidebar, allows selection of one fitted machine learning model at a time, and displays the model's estimated probability of Class 1, a visual probability scale, and a summary showing the complementary Class 0 probability. No patient-file upload is required. The scale is a visual representation of probability, not a clinical risk classification.

## Available model families

| Model | Registry key | Role |
|---|---|---|
| L2 Logistic Regression | `l2` | Principal candidate |
| Random Forest | `rf` | Principal candidate |
| Support Vector Machine | `svm` | Principal candidate |
| LASSO Logistic Regression | `lasso` | Additional candidate |
| Elastic Net Logistic Regression | `elastic_net` | Additional candidate |
| XGBoost | `xgboost` | Additional candidate |
| Multilayer Perceptron | `mlp` | Additional candidate |

Seven fitted pipelines were verified locally. A deployed instance lists only model artifacts available in its configured model directory. Local availability does not imply authorization for external hosting.

## Getting started

1. Obtain a permitted copy of the project and the authorized fitted model artifacts.
2. Create an isolated Python 3.11 environment; the locally verified runtime is Python 3.11.18.
3. Install the pinned runtime packages from `requirements.txt`.
4. Run the synthetic verification script before launching the application.

For a fresh Windows environment with `uv` installed:

```powershell
uv venv --python 3.11 --seed .venv-deploy
.\.venv-deploy\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-deploy\Scripts\python.exe -m pip check
.\.venv-deploy\Scripts\python.exe scripts/run_prediction.py
.\.venv-deploy\Scripts\python.exe -m streamlit run app.py
```

Do not overwrite an existing working environment. The synthetic test requires access to the appropriate trusted model artifacts. For cloud deployment, see [Deployment guide](docs/DEPLOYMENT.md).

## How to use the research interface

1. Enter hypothetical values for all supported predictors in the sidebar. Numerical defaults are development-cohort medians.
2. Confirm that all 28 supported predictors are completed.
3. Open the **Prediction** tab and choose an available machine learning model.
4. Select **Generate prediction**.
5. Review the estimated probability and prediction summary. Changing inputs or the selected model clears the previous result.

The original models support a specified set of categorical values. For example, the preferred-language option **Other** is shown for completeness but cannot be used for prediction with the current fitted pipelines. Do not substitute a different category merely to obtain a prediction.

## Project structure

```text
Brachy-Time/
├── app.py                    # Streamlit application
├── assets/
│   └── logo.png              # Calendar brand and favicon
├── .streamlit/
│   └── config.toml           # Application theme
├── src/brachytime/           # Predictor schema, model registry, loading and inference
├── scripts/
│   ├── inference_worker.py   # Model inference worker
│   └── run_prediction.py     # Synthetic software verification
├── models/legacy/            # Trusted, approved model artifacts (not committed by default)
├── docs/
│   ├── MODEL_CARD.md
│   └── DEPLOYMENT.md
├── requirements.txt          # Pinned deployment runtime dependencies
├── pyproject.toml
├── LICENSE
└── README.md
```

## Model development and limitations

The models were developed using a single-institution cohort of 97 observations, 28 predictors, and repeated stratified nested cross-validation (five outer folds, ten repetitions and four inner folds). See [Model card](docs/MODEL_CARD.md) for the intended outcome, available model families, software verification, and limitations.

The original patient-level dataset, original workbooks, individual prediction outputs, and other research data are not included in this repository. Model artifacts also require appropriate authorization and disclosure-risk review before being shared or hosted externally.

## Licensing and attribution

See [LICENSE](LICENSE) for the interim rights notice. No open-source or research-use license is granted at this stage; ownership and permission for external distribution are pending confirmation by the authorized rights holder(s). Access to a hosted demonstration does not itself grant rights to redistribute source code, model files, datasets or institutional marks. Third-party dependencies retain their own license terms. Institutional affiliation identifies the developer's affiliation and does not imply institutional endorsement or approval of clinical use.

## Contact

**Alexander F. I. Osman**

Department of Radiation Oncology · VCU School of Medicine

Technical support: [osmanaf@vcu.edu](mailto:osmanaf@vcu.edu)
