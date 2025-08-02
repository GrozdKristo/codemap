import typer
from codemap.parser import parse_repo
from codemap.graph import generate_graph

cli = typer.Typer()

@cli.command()
def map(path: str, out: str = "codemap.svg"):
    data = parse_repo(path)
    generate_graph(data, out)
    print(f"Code map saved to: {out}")
