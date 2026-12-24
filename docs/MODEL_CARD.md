# Brachy-Time — Model card

Status: research prototype, development release 0.1.0.

## Intended purpose and scope

Brachy-Time is a research interface for exploring model-estimated probabilities of prolonged overall treatment time in cervical cancer radiotherapy. The binary target is `OTT_gt_50d`: Class 0 represents OTT ≤ 50 days, and Class 1 represents OTT > 50 days. The output is a model probability, not a predicted number of treatment days or a clinical recommendation. A display of complementary probabilities is not evidence of clinical calibration.

The application is intended for hypothetical examples and methodological evaluation only. It must not be used for patient-specific clinical decisions, scheduling or treatment recommendations, risk-based clinical triage, or as a replacement for professional judgment. No validated clinical decision threshold is established.

## Development cohort and method

- Development cohort: 97 observations at a single institution.
- Feature set: 28 predictors (10 numerical inputs, including numeric BMI category codes, and 18 categorical predictors).
- Development evaluation: repeated stratified nested cross-validation with five outer folds, ten repetitions, and four inner folds.
- The final deployable pipelines include fitted preprocessing and classifiers. Full-development-data fits are for inference, not independent validation performance estimates.
- External validation has not been completed. No clinical performance, calibration, fairness, or transportability claim is made by this document.

## Inputs

Predictor groups are demographics, socioeconomic and support factors, geographic factors, clinical characteristics and treatment characteristics. Treatment-dose and fraction-count predictors refer to the original prescription, not completed treatment. Numerical controls are bounded by observed development-cohort ranges, which are not clinical limits, and use cohort medians as defaults. Categorical labels and codes are defined in the versioned `src/brachytime/schema.py` and `feature_definitions.py` files.

Only supported input codes should be used. Existing fitted pipelines contain English and Spanish language categories; the UI blocks prediction with Other. Distances and other input units should be documented from the study data dictionary before release rather than inferred. This interface must not be used to collect identifiable patient information.

## Model registry

| Key | Model | Artifact filename |
|---|---|---|
| `l2` | L2 Logistic Regression | `final_L2_logistic_pipeline.joblib` |
| `rf` | Random Forest | `final_random_forest_pipeline.joblib` |
| `svm` | Support Vector Machine | `final_svm_pipeline.joblib` |
| `lasso` | LASSO Logistic Regression | `final_lasso_pipeline.joblib` |
| `elastic_net` | Elastic Net Logistic Regression | `final_elastic_net_pipeline.joblib` |
| `xgboost` | XGBoost | `final_xgboost_pipeline.joblib` |
| `mlp` | Multilayer Perceptron | `final_mlp_pipeline.joblib` |

Model files are local, pretrained pipelines. Load trusted artifacts only; their availability in the local registry does not confer permission to distribute them.

## Software compatibility verification

The original model runtime used Python 3.10.11. The deployment compatibility test used Python 3.11.18 with scikit-learn 1.2.1, NumPy 1.26.4, pandas 2.2.2, SciPy 1.15.3, joblib 1.2.0 and XGBoost 3.0.2. All seven pipelines reproduced the following displayed values on one predefined synthetic input:

| Model | Original runtime | Deployment test runtime |
|---|---:|---:|
| L2 Logistic Regression | 51.43% | 51.43% |
| Random Forest | 55.57% | 55.57% |
| Support Vector Machine | 58.81% | 58.81% |
| LASSO Logistic Regression | 55.71% | 55.71% |
| Elastic Net Logistic Regression | 52.40% | 52.40% |
| XGBoost | 48.66% | 48.66% |
| Multilayer Perceptron | 50.61% | 50.61% |

These numbers demonstrate reproducibility on one synthetic software test at displayed precision; they are not patient predictions, independent model performance, clinical validation, or proof of identical predictions for all inputs. Additional software regression tests and external evaluation are needed before any broader use.

## Limitations and safeguards

- Small, single-institution development cohort; potential overfitting and limited generalizability.
- Model estimates may vary across institutions, practices, populations and time periods.
- Socioeconomic, geographic and demographic predictors require careful assessment of fairness, representativeness and potential disparities.
- No validated clinical decision threshold, no guarantee of calibrated probabilities, and no clinical recommendations.
- Release only authorized artifacts following disclosure-risk and institutional review. Support-vector models can retain transformed training examples in their fitted state; keeping a repository private alone does not eliminate disclosure concerns.
- Do not include patient workbooks, patient-level prediction outputs, sensitive research records or credentials in a remote repository. Do not enter real patient data into the public demo.

## Maintenance

Re-evaluate, version and document the pipelines when new development data or dependency versions are introduced. Record the training recipe, input schema, model metadata, software environment, internal evaluation and independent validation evidence. Preserve reproducible previous artifacts in an approved controlled location. Separate research evaluation from the eventual application release process.
