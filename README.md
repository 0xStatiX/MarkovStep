# MarkovStep

MarkovStep is a tiny utility for running discrete-time Markov chain experiments from a declarative YAML definition. Point it at a transition matrix, pick a starting state, and receive state trajectories plus stationary hints.

## Quick Use

```bash
pip install -e .
markov-step simulate examples/weather.yaml --steps 12 --runs 3
```

## Features

- Parse lightweight YAML chain descriptions with named states.
- Simulate multiple runs with optional random seeds.
- Estimate empirical state occupancy for stationary intuition.

## Testing

```bash
pip install -e .[dev]
pytest
```