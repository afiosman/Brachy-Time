"""Execute model inference in the compatible Python environment."""

import json
import sys
from pathlib import Path


PROJECT_DIRECTORY = Path(__file__).resolve().parents[1]

sys.path.insert(
    0,
    str(PROJECT_DIRECTORY / "src"),
)

from brachytime.prediction import compare_models


def main() -> None:

    request = json.load(sys.stdin)

    results = compare_models(
        model_keys=request["model_keys"],
        inputs=request["inputs"],
    )

    json.dump(results, sys.stdout, allow_nan=False)


if __name__ == "__main__":
    main()
