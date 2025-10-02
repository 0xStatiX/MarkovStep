from __future__ import annotations

from pathlib import Path

from markov_step.loader import load_chain


def test_load_chain(tmp_path: Path) -> None:
    path = tmp_path / "chain.yaml"
    path.write_text(
        """
        states:
          - A
          - B
        transition:
          A:
            A: 0.5
            B: 0.5
          B:
            A: 0.4
            B: 0.6
        """,
        encoding="utf-8",
    )
    spec = load_chain(path)
    assert spec.states == ["A", "B"]