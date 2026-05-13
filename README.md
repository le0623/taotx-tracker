# Taostats transfers helper

Thin wrapper around the Taostats [Get Transfers](https://docs.taostats.io/reference/get-transfers) API (`GET /api/transfer/v1`).

## Setup

```bash
cd taostats-indexer
pip install -r requirements.txt
```

## Using `get_transfers`

Import and pass an **SS58 address** as the first argument. The function returns a `requests.Response`.

```python
from main import get_transfers

r = get_transfers("5CXGPMnq9RCCLUEvp9G2iUuabw69TSFM155UVS1S4Zmusaxv", limit=50)
r.raise_for_status()
data = r.json()
```

### Optional keyword arguments

| Parameter | API query param | Notes |
|-----------|-----------------|--------|
| `network` | `network` | `finney` (default), `nakamoto`, `kusanagi` |
| `from_address` | `from` | SS58 or hex counterpart |
| `to_address` | `to` | SS58 or hex counterpart |
| `transaction_hash` | `transaction_hash` | |
| `extrinsic_id` | `extrinsic_id` | |
| `amount_min`, `amount_max` | `amount_min`, `amount_max` | RAO as **strings** per API |
| `block_number` | `block_number` | single block |
| `block_start`, `block_end` | `block_start`, `block_end` | range |
| `timestamp_start`, `timestamp_end` | `timestamp_start`, `timestamp_end` | Unix **seconds** |
| `page` | `page` | |
| `limit` | `limit` | default `50`, max `200` |
| `order` | `order` | e.g. `timestamp_desc`, `block_number_desc` |
| `authorization` | (header `Authorization`) | overrides env and default below |
| `timeout` | — | HTTP timeout seconds |

Example with filters:

```python
r = get_transfers(
    "5CXGPMnq9RCCLUEvp9G2iUuabw69TSFM155UVS1S4Zmusaxv",
    block_start=8_170_000,
    block_end=8_171_000,
    order="timestamp_desc",
    limit=200,
)
```

### Authentication

Credential used (first hit wins):

1. `authorization="tao-<id>:<secret>"`
2. Environment variable `TAOSTATS_AUTHORIZATION`
3. Built-in default in `main.py` (`DEFAULT_TAOSTATS_AUTHORIZATION`)

## Command line

Same filters as flags; positional address is required.

```bash
python main.py 5CXGPMnq9RCCLUEvp9G2iUuabw69TSFM155UVS1S4Zmusaxv --limit 50 --order timestamp_desc
```

Use `python main.py -h` for the full argument list.
