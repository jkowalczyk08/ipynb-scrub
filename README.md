# ipynb-scrub: nb-scrub

`nb-scrub` is a lightweight command-line utility for scrubbing Jupyter notebooks. It removes all code cells, leaving only the markdown cells, making it ideal for self-testing and revision of learning materials using the active recall method. When learning, instead of just going through the notebook try to scrub the code and redo it yourself.

## Features

*   **Removes Code Cells**: Strips out all `code` cells from a `.ipynb` file.
*   **Preserves Markdown**: Keeps all `markdown` cells intact.
*   **Cleans Metadata**: Generates a new notebook with minimal metadata, making it appear as if freshly created.
*   **CLI Interface**: Easy to use via the command line.

## Testing

The project includes a suite of unit tests using `pytest` to ensure the scrubbing logic works as expected.

1.  **Install development dependencies**:
    ```bash
    pip install -e '.[dev]'
    ```
    This command will install `pytest` and other development-related packages.

2.  **Run tests**:
    From the root of the project directory, execute:
    ```bash
    pytest
    ```
    This will run all tests in the `tests/` directory.

## Installation

To install `nb-scrub`, follow these steps:

1.  **Clone the repository**
2.  **Install the package in editable mode**:
    ```bash
    pip install -e .
    ```
    This command installs the necessary dependencies and makes the `nb-scrub` command available in your terminal.

## Usage

Run `nb-scrub` from your terminal, providing the path to your input notebook and the desired output file path.

```bash
nb-scrub <input_notebook.ipynb> <output_notebook.ipynb>
```

### Example

Let's say you have a notebook named `my_tutorial.ipynb` with a mix of code and markdown cells. To create a scrubbed version named `my_tutorial_clean.ipynb`:

```bash
nb-scrub my_tutorial.ipynb my_tutorial_clean.ipynb
```

The `my_tutorial_clean.ipynb` file will then contain only the markdown content from the original notebook.
