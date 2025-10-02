from __future__ import annotations

from markov_step.loader import ChainSpec
from markov_step.simulator import MarkovChain


def test_simulation_runs() -> None:
    spec = ChainSpec(
        states=["A", "B"],
        transition={
            "A": {"A": 0.2, "B": 0.8},
            "B": {"A": 0.6, "B": 0.4},
        },
    )
    chain = MarkovChain(spec)
    runs = chain.simulate(start="A", steps=4, runs=2, seed=42)
    assert len(runs) == 2
    assert all(len(run.states) == 5 for run in runs)


def test_stationary_hint_normalizes() -> None:
    spec = ChainSpec(
        states=["A", "B"],
        transition={
            "A": {"A": 0.9, "B": 0.1},
            "B": {"A": 0.4, "B": 0.6},
        },
    )
    chain = MarkovChain(spec)
    hint = chain.stationary_hint()
    assert abs(float(sum(hint)) - 1.0) < 1e-6