"""Retrieve and verify the approved, private Brachy-Time model release.

Model contents are never included in the public source repository. Download
credentials are provided by Streamlit secrets and never logged or embedded in
URLs. Only the fixed release and seven allowlisted filenames are accepted.
"""

import base64
import binascii
import hashlib
import json
import os
import tempfile
import threading
from collections.abc import Mapping
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import (
    HTTPRedirectHandler,
    Request,
    build_opener,
)

from .config import MODEL_DIRECTORY


# ============================================================
# 1. APPROVED MODEL RELEASE
# ============================================================

MODEL_REPOSITORY = "afiosman/Brachy-Time-Models"
MODEL_RELEASE_REF = "4863086c5939a6632d5a32bb099202ccace4cb4a"

# filename: (expected size in bytes, SHA-256 digest)
MODEL_MANIFEST = {
    "final_L2_logistic_pipeline.joblib": (
        11827,
        "f34cf265065cdb276b6d139b32e6ab5b270e6664ccff63c3c0950ae611b01ca5",
    ),
    "final_random_forest_pipeline.joblib": (
        674840,
        "d6733976567f1bc9893119268d153a0e4e1672d332f806f550d5751ab148841d",
    ),
    "final_svm_pipeline.joblib": (
        60099,
        "e2e6d7f0b763073b5a3a3ceae4502a7555ebc2a2c67d6a89376d6145cdd910eb",
    ),
    "final_lasso_pipeline.joblib": (
        11859,
        "a5d8e2685e41fc736f54626c58c40b31658141576a1acae56cc83305383d35ca",
    ),
    "final_elastic_net_pipeline.joblib": (
        11815,
        "db25cceec730e45047e51cc1b4a16feab3144ad9639c8ea4c8c3055b298f99a1",
    ),
    "final_xgboost_pipeline.joblib": (
        88946,
        "c260d2792a8043f8108e848f3e28e3be01fa6aba40aa9614bb10d76f91c68ba5",
    ),
    "final_mlp_pipeline.joblib": (
        16985,
        "2bcad058c8ef1f06a3fc4e7f0c2ef6e4bb02e809237b67e580a0cd70d8cd4eba",
    ),
}

_REQUEST_TIMEOUT_SECONDS = 30
_MAX_RESPONSE_BYTES = 2_000_000
_MODEL_LOCK = threading.Lock()


# ============================================================
# 2. ERROR TYPES AND INTEGRITY CHECKS
# ============================================================

class ModelStoreError(RuntimeError):
    """A safe-to-log model preparation error."""


class ModelStoreCredentialsRequired(ModelStoreError):
    """One or more models are missing and credentials are required."""


def _verify_bytes(filename: str, content: bytes) -> None:
    """Reject files that do not match the pinned release manifest."""

    expected_size, expected_sha256 = MODEL_MANIFEST[filename]

    if len(content) != expected_size:
        raise ModelStoreError(f"Unexpected model size: {filename}")

    actual_sha256 = hashlib.sha256(content).hexdigest()

    if actual_sha256 != expected_sha256:
        raise ModelStoreError(f"Model checksum mismatch: {filename}")


def _verify_existing_model(path: Path, filename: str) -> bool:
    """Return False if absent, or verify an existing regular file."""

    if path.is_symlink():
        raise ModelStoreError(f"Unexpected model symlink: {filename}")

    if not path.exists():
        return False

    if not path.is_file():
        raise ModelStoreError(f"Unexpected model path: {filename}")

    try:
        if path.stat().st_size != MODEL_MANIFEST[filename][0]:
            raise ModelStoreError(f"Unexpected model size: {filename}")

        _verify_bytes(filename, path.read_bytes())

    except OSError:
        raise ModelStoreError(f"Could not read model: {filename}") from None

    return True


# ============================================================
# 3. AUTHENTICATED DOWNLOAD
# ============================================================

class _NoRedirects(HTTPRedirectHandler):
    """Do not forward a credential-bearing request to another URL."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = build_opener(_NoRedirects())


def _download_model(filename: str, token: str) -> bytes:
    """Read a pinned file via the GitHub contents API and verify bytes."""

    endpoint = (
        f"https://api.github.com/repos/{MODEL_REPOSITORY}/contents/"
        f"{quote(filename, safe='')}?"
        f"{urlencode({'ref': MODEL_RELEASE_REF})}"
    )

    request = Request(
        endpoint,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Brachy-Time/0.1.0",
        },
        method="GET",
    )

    try:
        with _OPENER.open(
            request,
            timeout=_REQUEST_TIMEOUT_SECONDS,
        ) as response:
            body = response.read(_MAX_RESPONSE_BYTES + 1)

    except HTTPError as error:
        # Do not include response body, request headers or credentials.
        raise ModelStoreError(
            f"GitHub returned HTTP {error.code} for {filename}."
        ) from None

    except (URLError, TimeoutError, OSError):
        raise ModelStoreError(
            f"Network access failed for {filename}."
        ) from None

    if len(body) > _MAX_RESPONSE_BYTES:
        raise ModelStoreError(f"Oversized GitHub response: {filename}")

    try:
        payload = json.loads(body)

        if (
            not isinstance(payload, dict)
            or payload.get("type") != "file"
            or payload.get("name") != filename
            or payload.get("encoding") != "base64"
            or payload.get("size") != MODEL_MANIFEST[filename][0]
            or not isinstance(payload.get("content"), str)
        ):
            raise ValueError("Unexpected content metadata")

        content = base64.b64decode(
            "".join(payload["content"].split()),
            validate=True,
        )

    except (ValueError, TypeError, KeyError, binascii.Error):
        raise ModelStoreError(
            f"Invalid GitHub file response: {filename}."
        ) from None

    _verify_bytes(filename, content)

    return content


# ============================================================
# 4. VERIFIED LOCAL STORAGE
# ============================================================

def _write_verified_model(path: Path, content: bytes) -> None:
    """Write only verified bytes and publish atomically in the model folder."""

    _verify_bytes(path.name, content)

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=path.parent,
            prefix=".model-",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(content)

        os.replace(temporary_path, path)

    except OSError:
        raise ModelStoreError(f"Could not save model: {path.name}") from None

    finally:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                # The original save error remains the primary failure.
                pass


# ============================================================
# 5. MODEL RELEASE PREPARATION
# ============================================================

def ensure_model_files(
    settings: Mapping[str, object] | None = None,
) -> None:
    """Verify all local models or download missing ones from the pinned release.

    Existing files with incorrect checksums are rejected, not overwritten. All
    missing files are downloaded and verified before any are written. The lock
    prevents concurrent sessions in the same process from racing downloads.
    """

    with _MODEL_LOCK:

        missing = [
            filename
            for filename in MODEL_MANIFEST
            if not _verify_existing_model(
                MODEL_DIRECTORY / filename,
                filename,
            )
        ]

        # Existing local models are verified without requiring credentials.
        if not missing:
            return

        if settings is None:
            raise ModelStoreCredentialsRequired(
                "Missing models; private model store credentials are required."
            )

        if (
            settings.get("repository") != MODEL_REPOSITORY
            or settings.get("ref") != MODEL_RELEASE_REF
        ):
            raise ModelStoreError(
                "Model store repository or release does not match the manifest."
            )

        token = settings.get("token")

        if not isinstance(token, str) or not token.strip():
            raise ModelStoreError("Model store access token is missing.")

        token = token.strip()

        # A bearer credential must never contain header separators.
        if any(char.isspace() for char in token):
            raise ModelStoreError("Model store access token format is invalid.")

        downloads = {
            filename: _download_model(filename, token)
            for filename in missing
        }

        try:
            MODEL_DIRECTORY.mkdir(parents=True, exist_ok=True)
        except OSError:
            raise ModelStoreError("Could not create model directory.") from None

        for filename, content in downloads.items():
            _write_verified_model(MODEL_DIRECTORY / filename, content)

        # Confirm the complete release before enabling inference.
        for filename in MODEL_MANIFEST:
            if not _verify_existing_model(MODEL_DIRECTORY / filename, filename):
                raise ModelStoreError(f"Model missing after preparation: {filename}")


def prepare_streamlit_models() -> None:
    """Prepare models, reading Streamlit secrets only when downloads are needed."""

    try:
        ensure_model_files()
        return

    except ModelStoreCredentialsRequired:
        pass

    import streamlit as st

    try:
        settings = st.secrets["model_store"]
    except Exception:
        # Avoid logging exceptions that might include secret configuration.
        raise ModelStoreError(
            "Private model store credentials are not configured."
        ) from None

    ensure_model_files(settings)
