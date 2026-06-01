from __future__ import annotations
import logging
from typing import Any, Dict, Optional

from .client import BinanceClient, BinanceAPIError
from .validators import validate_all, ValidationError

logger = logging.getLogger("trading_bot.orders")


def _print_summary(params: dict) -> None:
    print("\n" + "=" * 50)
    print("  ORDER REQUEST SUMMARY")
    print("=" * 50)
    for k, v in params.items():
        if v is not None:
            print(f"  {k:<12}: {v}")
    print("=" * 50)


def _print_response(response: Dict[str, Any]) -> None:
    print("\n  ORDER RESPONSE")
    print("-" * 50)
    fields = ["orderId", "symbol", "side", "type", "status",
              "origQty", "executedQty", "avgPrice", "price",
              "timeInForce", "updateTime"]
    for f in fields:
        if f in response:
            print(f"  {f:<14}: {response[f]}")
    print("-" * 50)


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None,
) -> Dict[str, Any]:
    # Validate
    try:
        params = validate_all(symbol, side, order_type, quantity, price)
    except ValidationError as exc:
        logger.error("Validation failed: %s", exc)
        print(f"\n  [ERROR] Validation: {exc}")
        raise

    _print_summary({
        "Symbol": params["symbol"],
        "Side": params["side"],
        "Type": params["order_type"],
        "Quantity": params["quantity"],
        "Price": params["price"],
    })

    # Place
    try:
        response = client.place_order(
            symbol=params["symbol"],
            side=params["side"],
            order_type=params["order_type"],
            quantity=params["quantity"],
            price=params["price"],
        )
    except BinanceAPIError as exc:
        logger.error("API error placing order: %s", exc)
        print(f"\n  [FAILED] Binance API error {exc.code}: {exc.message}")
        raise
    except (ConnectionError, TimeoutError) as exc:
        logger.error("Network error: %s", exc)
        print(f"\n  [FAILED] Network error: {exc}")
        raise

    _print_response(response)
    print("\n  [SUCCESS] Order submitted to Binance Futures Testnet.\n")
    return response
