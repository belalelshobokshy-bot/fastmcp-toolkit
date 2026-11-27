
import sys
from pathlib import Path

import pytest

project_root = Path(__file__).resolve().parents[1]

for package_path in (project_root, project_root / "src"):
    if package_path.is_dir():
        sys.path.insert(0, str(package_path))

from calculator_mcp.client import chat  # noqa: E402  # pyright: ignore[reportMissingImports]
from calculator_mcp.config import Settings  # noqa: E402  # pyright: ignore[reportMissingImports]

settings = Settings()

has_model_configuration = bool(
    settings.SOVEREIGNEG_BASE_URL
    and settings.SOVEREIGNEG_API_KEY
    and settings.SOVEREIGNEG_API_KEY.get_secret_value()
    and settings.MODEL_NAME
)


@pytest.mark.skipif(
    not has_model_configuration,
    reason="Model connection settings are not configured.",
)
def test_model_connection():
    response = chat("Say hello in Arabic.")

    assert isinstance(response, str)
    assert len(response) > 0

    print(response)
