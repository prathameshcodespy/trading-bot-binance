# Binance Futures Testnet Trading Bot

A clean Python CLI application to place Market, Limit, and Stop-Market orders on **Binance Futures Testnet (USDT-M)**.

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # Binance REST API wrapper (signing, requests, error handling)
    orders.py          # Order placement logic + formatted output
    validators.py      # Input validation for all CLI parameters
    logging_config.py  # Structured logging to file + console
  cli.py               # CLI entry point (argparse)
  logs/                # Auto-created; log files written here
  requirements.txt
  README.md
```

---

## Setup

### 1. Get Testnet API credentials

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with GitHub
3. Click **API Key** → generate a key pair
4. Copy your API Key and Secret

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set environment variables

```bash
# Linux / macOS
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"

# Windows (PowerShell)
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

Alternatively, pass credentials directly via `--api-key` and `--api-secret` flags.

---

## How to Run

### Market order (BUY)

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit order (SELL)

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

### Stop-Market order (bonus — third order type)

```bash
python cli.py --symbol ETHUSDT --side BUY --type STOP_MARKET --quantity 0.01 --stop-price 2100
```

### Debug logging

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-level DEBUG
```

### Pass credentials inline

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 \
  --api-key YOUR_KEY --api-secret YOUR_SECRET
```

---

## Example Output

```
==================================================
  ORDER REQUEST SUMMARY
==================================================
  Symbol      : BTCUSDT
  Side        : BUY
  Type        : MARKET
  Quantity    : 0.001
  Price       : None
==================================================

  ORDER RESPONSE
--------------------------------------------------
  orderId       : 4739201
  symbol        : BTCUSDT
  side          : BUY
  type          : MARKET
  status        : FILLED
  origQty       : 0.001
  executedQty   : 0.001
  avgPrice      : 67543.20
--------------------------------------------------

  [SUCCESS] Order submitted to Binance Futures Testnet.
```

---

## Logging

Logs are written to `logs/trading_bot_YYYYMMDD.log` automatically.

Each log entry captures:
- API request parameters (signature excluded)
- Full API response body
- Validation errors
- Network/timeout failures

---

## Assumptions

- All orders target **Binance Futures Testnet USDT-M** (`https://testnet.binancefuture.com`)
- Quantity and price precision must match the symbol's trading rules on the testnet (e.g. BTCUSDT: quantity step 0.001)
- No persistent state — each CLI invocation is stateless
- `timeInForce` defaults to `GTC` for Limit orders

---

## Bonus Feature

**Stop-Market orders** are supported as a third order type via `--type STOP_MARKET --stop-price <price>`.
