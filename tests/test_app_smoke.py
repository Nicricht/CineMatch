from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


def test_app_starts_without_exceptions():
    app = AppTest.from_file(str(APP_PATH), default_timeout=120).run()
    assert not app.exception
    assert len(app.selectbox) >= 1
    assert len(app.multiselect) >= 1
    assert len(app.slider) >= 2
