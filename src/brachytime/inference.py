"""Bridge between the application and model inference environment."""

import json
import os
import subprocess
import sys

from .config import PROJECT_DIRECTORY


def run_inference(
    model_keys: list[str],
    inputs: dict,
) -> dict[str, float]:

    python_executable = os.environ.get(
        "BRACHYTIME_MODEL_PYTHON",
        sys.executable,
    )

    worker_path = (
        PROJECT_DIRECTORY
        / "scripts"
        / "inference_worker.py"
    )

    request = {
        "model_keys": model_keys,
        "inputs": inputs,
    }

    result = subprocess.run(
        [
            python_executable,
            str(worker_path),
        ],
        input=json.dumps(request, allow_nan=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=PROJECT_DIRECTORY,
        timeout=60,
    )

    if result.returncode != 0:
        raise RuntimeError(
            "Model inference failed. "
            "Check the model environment and input configuration."
        )

    return json.loads(result.stdout)
