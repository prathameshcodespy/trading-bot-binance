#!/usr/bin/env python3
"""
trading_bot CLI — place orders on Binance Futures Testnet.

Usage examples:
  python cli.py --symbol BTCUSDT --side BUY  --type MARKET --quantity 0.001
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT  --quantity 0.001 --price 50000
  python cli.py --symbol ETHUSDT --side BUY  --type STOP_MARKET --quantity 0.01 --stop-price 2000
"""
from __future__ import annotations
import argparse
import os
import sys

from bot.logging_config import setup_logging
from bot.client import BinanceClient, BinanceAPIError
from bot.orders import place_order
from bot.validators import ValidationError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Place orders on Binance Futures Testnet (USDT-M)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--symbol",     required=True,  help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",       required=True,  choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type",       required=True,  dest="order_type",
                        choices=["MARKET", "LIMIT", "STOP_MARKET"], help="Order type")
    parser.add_argument("--quantity",   required=True,  help="Order quantity (e.g. 0.001)")
    parser.add_argument("--price",      default=None,   help="Limit price (required for LIMIT)")
    parser.add_argument("--stop-price", default=None,   dest="stop_price",
                        help="Stop price (required for STOP_MARKET)")
    parser.add_argument("--log-level",  default="INFO",
                        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                        help="Logging verbosity (default: INFO)")
    parser.add_argument("--api-key",    default=None,
                        help="Binance API key (or set BINANCE_API_KEY env var)")
    parser.add_argument("--api-secret", default=None,
                        help="Binance API secret (or set BINANCE_API_SECRET env var)")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    logger = setup_logging(args.log_level)

    # Resolve credentials: CLI flag > env var
    api_key = args.api_key or os.environ.get("BINANCE_API_KEY", "")
    api_secret = args.api_secret or os.environ.get("BINANCE_API_SECRET", "")

    if not api_key or not api_secret:
        print(
            "\n[ERROR] API credentials missing.\n"
            "Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables,\n"
            "or pass --api-key and --api-secret flags.\n"
        )
        sys.exit(1)

    client = BinanceClient(api_key=api_key, api_secret=api_secret)

    try:
        place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price if args.order_type == "LIMIT" else args.stop_price,
        )
    except (ValidationError, BinanceAPIError, ConnectionError, TimeoutError):
        sys.exit(1)
    except Exception as exc:
        logger.exception("Unexpected error: %s", exc)
        print(f"\n[ERROR] Unexpected error: {exc}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
