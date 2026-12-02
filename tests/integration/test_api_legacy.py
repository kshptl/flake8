"""Integration tests for the legacy api."""
from __future__ import annotations

from flake8.api import legacy


def test_legacy_api(tmpdir):
    """A basic end-to-end test for the legacy api reporting errors."""
    with tmpdir.as_cwd():
        t_py = tmpdir.join("t.py")
        t_py.write("import os  # unused import\n")

        style_guide = legacy.get_style_guide()
        report = style_guide.check_files([t_py.strpath])
        assert report.total_errors == 1


def test_per_file_ignores_legacy_override_relative_to_cwd(tmpdir):
    tmpdir.join("setup.cfg").write(
        "[flake8]\nper-file-ignores = sub/*.py:E501\n",
    )
    subdir = tmpdir.mkdir("sub")
    t_py = subdir.mkdir("nested").join("t.py")
    t_py.write("import os\n")

    with subdir.as_cwd():
        style_guide = legacy.get_style_guide(
            per_file_ignores=["nested/*.py:F401"],
        )
        report = style_guide.check_files([t_py.strpath])
        assert report.total_errors == 0
