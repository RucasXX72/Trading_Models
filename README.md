# Trading Models

Technical indicators and trading models for price series.

## Project structure

```
Trading_Models/
├── src/
│   └── trading_models/      # the importable package
│       ├── __init__.py
│       └── indicators.py    # SMA, EMA
├── tests/
│   └── test_indicators.py
├── scripts/                 # standalone scripts, not part of the package
│   └── hello_world.py
├── pyproject.toml           # project metadata and tool settings
└── README.md
```

## Setup

```
pip install -e ".[dev]"
```

## Usage

```python
from trading_models import moving_average, exponential_moving_average

prices = [100, 102, 101, 105, 107, 106, 110]
moving_average(prices, 3)              # [101.0, 102.67, 104.33, 106.0, 107.67]
exponential_moving_average(prices, 3)  # [101.0, 103.0, 105.0, 105.5, 107.75]
```

## Development

```
pytest           # run tests
ruff check .     # lint
ruff format .    # format
mypy             # type-check
```
