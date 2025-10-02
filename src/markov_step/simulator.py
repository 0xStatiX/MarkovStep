from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence

import numpy as np

from .loader import ChainSpec


@dataclass
class SimulationRun:
    states: List[str]

    def occupancy(self) -> dict[str, float]:
        counts = {state: 0 for state in set(self.states)}
        for state in self.states:
            counts[state] += 1
        total = len(self.states)
        return {state: count / total for state, count in counts.items()}


class MarkovChain:
    def __init__(self, spec: ChainSpec):
        self._spec = spec
        self._index = {state: idx for idx, state in enumerate(spec.states)}
        self._matrix = self._build_matrix()

    def _build_matrix(self) -> np.ndarray:
        size = len(self._spec.states)
        matrix = np.zeros((size, size), dtype=float)
        for i, origin in enumerate(self._spec.states):
            row = self._spec.transition[origin]
            for dest, prob in row.items():
                matrix[i, self._index[dest]] = float(prob)
        return matrix

    def simulate(self, start: str, steps: int, runs: int = 1, seed: int | None = None) -> List[SimulationRun]:
        if start not in self._index:
            raise ValueError(f"Unknown start state: {start}")
        if steps <= 0 or runs <= 0:
            raise ValueError("steps and runs must be positive")
        rng = np.random.default_rng(seed)
        runs_out: List[SimulationRun] = []
        for _ in range(runs):
            trajectory = [start]
            current = start
            for _ in range(steps):
                probs = self._matrix[self._index[current]]
                next_state = rng.choice(self._spec.states, p=probs)
                trajectory.append(next_state)
                current = next_state
            runs_out.append(SimulationRun(states=trajectory))
        return runs_out

    def stationary_hint(self, vector: Sequence[float] | None = None) -> np.ndarray:
        size = len(self._spec.states)
        guess = np.asarray(vector if vector is not None else np.full(size, 1.0 / size))
        guess = guess / guess.sum()
        for _ in range(64):
            guess = guess @ self._matrix
        return guess