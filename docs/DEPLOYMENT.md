# Brachy-Time — Deployment guide

## Release prerequisites

The intended deployment uses a private GitHub repository with Streamlit Community Cloud, subject to project-owner and institutional authorization. The hosted application must remain a research demonstration for hypothetical inputs. An app being public does not mean its source repository or model files need to be public.

Before transferring any artifacts outside the approved local environment, verify the relevant institutional rights and research-data permissions, model disclosure risk, and hosting suitability. Do not publish a clinical decision-support product or upload patient-level datasets, validation outputs, or unauthorized model artifacts. Review the security posture and known vulnerabilities of pinned legacy dependencies before public release.

## Runtime tested locally

| Component | Version |
|---|---|
| Python | 3.11.18 |
| Streamlit | 1.69.0 |
| PyArrow | 25.0.1 |
| NumPy | 1.26.4 |
| pandas | 2.2.2 |
| SciPy | 1.15.3 |
| scikit-learn | 1.2.1 |
| joblib | 1.2.0 |
| XGBoost | 3.0.2 |

The local Python 3.11 model verification reproduced the original Python 3.10 displayed synthetic results for seven pipelines. Streamlit's table rendering requires PyArrow 25.0.1 in this environment: PyArrow 26 requires NumPy 2, which is incompatible with the preserved NumPy 1.26.4 stack. These pins are a compatibility baseline for this legacy release, not a recommendation to use old packages indefinitely.

## Local release check (Windows PowerShell)

Run from the project root with the deployment environment already created:

```powershell
.\.venv-deploy\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-deploy\Scripts\python.exe -m pip check
.\.venv-deploy\Scripts\python.exe scripts/run_prediction.py
```

Ensure the worker uses the deployment interpreter. The local legacy `BRACHYTIME_MODEL_PYTHON` environment variable, if set, points to a machine-specific interpreter and must not be set on Community Cloud. With the override unset, the application uses the interpreter running the app.

```powershell
$previousModelPython = $env:BRACHYTIME_MODEL_PYTHON
Remove-Item Env:BRACHYTIME_MODEL_PYTHON -ErrorAction SilentlyContinue
.\.venv-deploy\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

After stopping the test server, restore the previous override if needed:

```powershell
if ($previousModelPython) {
    $env:BRACHYTIME_MODEL_PYTHON = $previousModelPython
}
```

Check the logo, theme, all supported predictors, model dropdown, successful predictions, summary, probability scale, and About the models table. Verify that changing the selected model or a predictor clears previous results and that incomplete/unsupported inputs block prediction.

## Version control and approved model files

Keep local virtual environments, caches, secrets, patient-level research data, datasets and results out of the repository. Review staged filenames and content before every commit. Do not stage all files indiscriminately; never force-add the model directory as a whole.

Only include specifically authorized trusted model files. If no model artifact has been authorized for external hosting, keep the repository code-only and do not make a prediction-enabled public release. Do not commit the training dataset or patient-level development/validation predictions. If a code-only demonstration is published with appropriate authorization, clearly indicate that fitted models are unavailable and prediction is disabled.

## Community Cloud deployment settings

After all approvals, create a private GitHub repository, push the reviewed release branch and visit [Streamlit Community Cloud](https://share.streamlit.io/).

- Repository: the authorized private Brachy-Time repository.
- Branch: `main` (or the reviewed release branch).
- Main file path: `app.py`.
- Advanced settings → Python version: **3.11**, if offered.
- Dependency file: root `requirements.txt`, containing the locally tested pinned versions including PyArrow 25.0.1.
- Do not add a local Windows interpreter path to cloud secrets or environment variables.
- Proposed subdomain: `brachy-time.streamlit.app` (availability not established).

After the cloud build succeeds, keep access restricted for verification. Confirm the expected model registry, run the synthetic reference checks in the deployed environment, exercise the UI using hypothetical examples, and check the hosting logs for dependency or inference errors. Document differences and resolve them. Only change app-sharing settings to public after authorization and review. Do not make the repository public as a workaround.

## Official references

- [Streamlit Community Cloud — App dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
- [Streamlit — Share your app](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)
- [scikit-learn — Model persistence](https://scikit-learn.org/stable/model_persistence.html)
- [Apache Arrow 26.0.0 release notes](https://arrow.apache.org/blog/2026/10/08/26.0.0-release/)
