from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import yaml


@dataclass(frozen=True)
class ChainSpec:
    states: List[str]
    transition: Dict[str, Dict[str, float]]


def load_chain(path: str | Path) -> ChainSpec:
    payload = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    states = payload.get("states")
    transition = payload.get("transition")
    if not states or not transition:
        raise ValueError("states and transition must be provided")
    for state in states:
        if state not in transition:
            raise ValueError(f"Missing transition row for {state}")
        total = sum(float(transition[state].get(target, 0.0)) for target in states)
        if abs(total - 1.0) > 1e-6:
            raise ValueError(f"Transition row {state} must sum to 1.0 (found {total})")
    return ChainSpec(states=states, transition=transition)