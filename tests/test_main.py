from typer.testing import CliRunner
import nbformat
from main import app
import pytest

runner = CliRunner()

def test_scrbbr_removes_code_cells(tmp_path):
    # 1. Create a dummy input notebook in a temporary directory
    input_notebook_path = tmp_path / "input_notebook.ipynb"
    output_notebook_path = tmp_path / "output_notebook.ipynb"

    notebook_content = {
        "cells": [
            {"cell_type": "markdown", "source": "# Title", "metadata": nbformat.v4.new_notebook().metadata},
            {"cell_type": "code", "source": "print('hello')", "outputs": [], "execution_count": None, "metadata": nbformat.v4.new_notebook().metadata},
            {"cell_type": "markdown", "source": "## Section 2", "metadata": nbformat.v4.new_notebook().metadata},
            {"cell_type": "raw", "source": "some raw text", "metadata": nbformat.v4.new_notebook().metadata},
            {"cell_type": "code", "source": "a = 1", "outputs": [], "execution_count": None, "metadata": nbformat.v4.new_notebook().metadata},
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    notebook_content_node = nbformat.from_dict(notebook_content)
    with open(input_notebook_path, "w") as f:
        nbformat.write(notebook_content_node, f)

    # 2. Run the scrbbr command on the dummy notebook
    result = runner.invoke(app, [str(input_notebook_path), str(output_notebook_path)])

    # 3. Assert that the command executed successfully
    assert result.exit_code == 0
    assert "Successfully scrubbed notebook" in result.stdout

    # 4. Verify the output notebook
    with open(output_notebook_path, "r") as f:
        scrubbed_notebook = nbformat.read(f, as_version=4)

    # Assert that only markdown cells remain
    assert len(scrubbed_notebook.cells) == 2
    for cell in scrubbed_notebook.cells:
        assert cell.cell_type == "markdown"

    # Assert that the notebook-level metadata is minimal
    assert scrubbed_notebook.metadata == {}
