"""
Taostats transfers API — GET /api/transfer/v1
https://docs.taostats.io/reference/get-transfers

Auth resolution: optional ``authorization=`` kwarg → ``TAOSTATS_AUTHORIZATION``
env → built-in ``DEFAULT_TAOSTATS_AUTHORIZATION``.
"""

from __future__ import annotations

import os
from typing import Any

import requests

TRANSFERS_URL = "https://api.taostats.io/api/transfer/v1"

DEFAULT_TAOSTATS_AUTHORIZATION = (
    "tao-9a7c5938-8f3c-45ac-8606-09edd0aeec62:5798ab7d"
)

ORDER_CHOICES = frozenset(
    {
        "amount_asc",
        "amount_desc",
        "block_number_asc",
        "block_number_desc",
        "timestamp_asc",
        "timestamp_desc",
    }
)

def get_transfers(
    address: str,
    *,
    network: str = "finney",
    from_address: str | None = None,
    to_address: str | None = None,
    transaction_hash: str | None = None,
    extrinsic_id: str | None = None,
    amount_min: str | None = None,
    amount_max: str | None = None,
    block_number: int | None = None,
    block_start: int | None = None,
    block_end: int | None = None,
    timestamp_start: int | None = None,
    timestamp_end: int | None = None,
    page: int | None = None,
    limit: int = 50,
    order: str | None = None,
    authorization: str | None = None,
    timeout: float = 60.0,
) -> requests.Response:
    if limit > 200:
        raise ValueError("limit must be <= 200")

    if order is not None and order not in ORDER_CHOICES:
        raise ValueError(f"order must be one of {sorted(ORDER_CHOICES)}")

    auth = (
        authorization
        or os.environ.get("TAOSTATS_AUTHORIZATION")
        or DEFAULT_TAOSTATS_AUTHORIZATION
    )

    params: dict[str, Any] = {
        "network": network,
        "address": address,
        "limit": limit,
    }

    if from_address is not None:
        params["from"] = from_address
    if to_address is not None:
        params["to"] = to_address
    if transaction_hash is not None:
        params["transaction_hash"] = transaction_hash
    if extrinsic_id is not None:
        params["extrinsic_id"] = extrinsic_id
    if amount_min is not None:
        params["amount_min"] = amount_min
    if amount_max is not None:
        params["amount_max"] = amount_max
    if block_number is not None:
        params["block_number"] = block_number
    if block_start is not None:
        params["block_start"] = block_start
    if block_end is not None:
        params["block_end"] = block_end
    if timestamp_start is not None:
        params["timestamp_start"] = timestamp_start
    if timestamp_end is not None:
        params["timestamp_end"] = timestamp_end
    if page is not None:
        params["page"] = page
    if order is not None:
        params["order"] = order

    headers = {
        "accept": "application/json",
        "Authorization": auth,
    }

    return requests.get(TRANSFERS_URL, headers=headers, params=params, timeout=timeout)


def main() -> None:
    import argparse
    import json

    p = argparse.ArgumentParser(description="Fetch coldkey transfers via Taostats API.")
    p.add_argument("address", help="SS58 address (primary filter)")
    p.add_argument("--network", default="finney")
    p.add_argument("--from", dest="from_address", default=None, help="from SS58 / hex")
    p.add_argument("--to", dest="to_address", default=None, help="to SS58 / hex")
    p.add_argument("--transaction-hash", default=None)
    p.add_argument("--extrinsic-id", default=None)
    p.add_argument("--amount-min", default=None)
    p.add_argument("--amount-max", default=None)
    p.add_argument("--block-number", type=int, default=None)
    p.add_argument("--block-start", type=int, default=None)
    p.add_argument("--block-end", type=int, default=None)
    p.add_argument("--timestamp-start", type=int, default=None)
    p.add_argument("--timestamp-end", type=int, default=None)
    p.add_argument("--page", type=int, default=None)
    p.add_argument("--limit", type=int, default=50)
    p.add_argument("--order", choices=sorted(ORDER_CHOICES), default=None)
    args = p.parse_args()

    r = get_transfers(
        args.address,
        network=args.network,
        from_address=args.from_address,
        to_address=args.to_address,
        transaction_hash=args.transaction_hash,
        extrinsic_id=args.extrinsic_id,
        amount_min=args.amount_min,
        amount_max=args.amount_max,
        block_number=args.block_number,
        block_start=args.block_start,
        block_end=args.block_end,
        timestamp_start=args.timestamp_start,
        timestamp_end=args.timestamp_end,
        page=args.page,
        limit=args.limit,
        order=args.order,
    )
    r.raise_for_status()
    try:
        print(json.dumps(r.json(), indent=2))
    except Exception:
        print(r.text)


if __name__ == "__main__":
    main()
