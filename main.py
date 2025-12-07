import typer
from pathlib import Path
import nbformat

app = typer.Typer(name="nb-scrub")

@app.command()
def scrbbr(
    input_file: Path = typer.Argument(
        ..., help="The input Jupyter notebook file.", exists=True, dir_okay=False
    ),
    output_file: Path = typer.Argument(
        ..., help="The output file to save the scrubbed notebook."
    ),
):
    """
    Removes all code cells from a Jupyter notebook, leaving only markdown cells.
    """
    print(f"Loading notebook from: {input_file}")

    # Read the input notebook
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            notebook = nbformat.read(f, as_version=4)
    except Exception as e:
        typer.echo(f"Error reading input notebook: {e}", err=True)
        raise typer.Exit(code=1)

    # Create a new notebook object
    new_notebook = nbformat.v4.new_notebook()

    # Filter for markdown cells
    markdown_cells = []
    for cell in notebook.cells:
        if cell.cell_type == "markdown":
            # Create a new markdown cell to strip all metadata
            new_markdown_cell = nbformat.v4.new_markdown_cell(source=cell.source)
            markdown_cells.append(new_markdown_cell)

    new_notebook.cells = markdown_cells

    print(f"Scrubbed {len(notebook.cells) - len(markdown_cells)} code cells.")
    print(f"Saving scrubbed notebook to: {output_file}")

    # Write the new notebook to the output file
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            nbformat.write(new_notebook, f)
        typer.echo(f"Successfully scrubbed notebook to {output_file}")
    except Exception as e:
        typer.echo(f"Error writing output notebook: {e}", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()