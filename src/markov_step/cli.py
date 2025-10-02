from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from .loader import load_chain
from .simulator import MarkovChain

app = typer.Typer(help="Simulate Markov chains defined via YAML")


@app.command()
def simulate(
    path: Path,
    start: str,
    steps: int = typer.Option(10, help="Number of transitions"),
    runs: int = typer.Option(1, help="Independent runs"),
    seed: Optional[int] = typer.Option(None, help="Random seed"),
) -> None:
    spec = load_chain(path)
    chain = MarkovChain(spec)
    results = chain.simulate(start=start, steps=steps, runs=runs, seed=seed)
    for idx, run in enumerate(results, start=1):
        typer.echo(f"Run {idx}: {' -> '.join(run.states)}")
        typer.echo(f"  occupancy: {run.occupancy()}")


@app.command()
def stationary(path: Path) -> None:
    spec = load_chain(path)
    chain = MarkovChain(spec)
    distribution = chain.stationary_hint()
    typer.echo({state: float(prob) for state, prob in zip(spec.states, distribution)})


if __name__ == "__main__":
    app()