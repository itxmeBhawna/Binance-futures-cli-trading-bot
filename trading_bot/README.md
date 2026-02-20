# Binance Futures Testnet Trading Bot

A clean, production-style Python trading bot for placing orders on Binance Futures Testnet (USDT-M).

## Features

- **Market & Limit Orders**: Support for both MARKET and LIMIT order types
- **Long & Short**: Support for BUY and SELL sides
- **Comprehensive Logging**: All requests, responses, and errors logged to file
- **Input Validation**: Robust validation of all user inputs
- **Error Handling**: Graceful handling of API errors and network issues
- **Environment Variables**: Secure API key management via environment variables
- **Clean CLI**: User-friendly command-line interface with argparse

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py              # Package initialization
│   ├── client.py                # Binance API wrapper (REST calls)
│   ├── orders.py                # Order placement logic
│   ├── validators.py            # Input validation
│   ├── logging_config.py        # Logging configuration
│   └── cli.py                   # CLI entry point
├── __init__.py                  # Top-level package init
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── logs/                        # Log files (created automatically)
    └── trading_bot.log
```

## Setup

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### 2. Clone/Extract Project

```bash
cd trading_bot_project
```

### 3. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r trading_bot/requirements.txt
```

### 5. Set Up API Keys

Get your Binance Futures Testnet API keys from: https://testnet.binancefuture.com/

#### Option A: Environment Variables (Recommended)

Create a `.env` file in the project root:

```bash
# .env
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

Then load it before running (or use python-dotenv):

```bash
# Windows
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here

# macOS/Linux
export BINANCE_API_KEY=your_api_key_here
export BINANCE_API_SECRET=your_api_secret_here
```

#### Option B: System Environment Variables

Set them permanently in your system settings (recommended for production).

## Usage

### Market Order Examples

```bash
# Buy 0.001 BTC at market price
python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001

# Sell 1 ETH at market price
python -m bot.cli -s ETHUSDT -si SELL -t MARKET -q 1.0
```

### Limit Order Examples

```bash
# Buy 0.001 BTC at 45000 USDT
python -m bot.cli -s BTCUSDT -si BUY -t LIMIT -q 0.001 -p 45000

# Sell 1 ETH at 2500 USDT
python -m bot.cli -s ETHUSDT -si SELL -t LIMIT -q 1.0 -p 2500
```

### Command-line Arguments

| Argument | Short | Required | Choices | Description |
|----------|-------|----------|---------|-------------|
| `--symbol` | `-s` | ✓ | Any symbol | Trading symbol (e.g., BTCUSDT, ETHUSDT) |
| `--side` | `-si` | ✓ | BUY, SELL | Order side |
| `--type` | `-t` | ✓ | MARKET, LIMIT | Order type |
| `--quantity` | `-q` | ✓ | Any positive number | Order quantity |
| `--price` | `-p` | ✗ (✓ for LIMIT) | Any positive number | Price (required for LIMIT orders) |
| `--verbose` | `-v` | ✗ | - | Enable verbose logging |
| `--help` | `-h` | ✗ | - | Show help message |

### Help

```bash
python -m bot.cli --help
```

## Logging

All trading activity is logged to `logs/trading_bot.log`:

- **DEBUG**: Detailed request/response information
- **INFO**: Order placements and main events
- **ERROR**: API errors and exceptions

The log file is created automatically in the `logs/` directory.

### Example Log Entries

```
2026-02-19 14:30:45 - trading_bot - INFO - Binance client initialized
2026-02-19 14:30:45 - trading_bot - INFO - Placing MARKET order: BUY 0.001 BTCUSDT @ market price
2026-02-19 14:30:46 - trading_bot - DEBUG - Making POST request to https://testnet.binancefuture.com/fapi/v1/order?...
2026-02-19 14:30:46 - trading_bot - DEBUG - Response status: 200
2026-02-19 14:30:46 - trading_bot - INFO - Order placed successfully: 12345678
```

You can tail the log in real-time:

```bash
# Windows
Get-Content logs/trading_bot.log -Wait -Tail 20

# macOS/Linux
tail -f logs/trading_bot.log
```

## Output Example

### Successful Order

```
============================================================
✓ ORDER PLACED SUCCESSFULLY
============================================================

REQUEST SUMMARY:
  Symbol:      BTCUSDT
  Side:        BUY
  Order Type:  MARKET
  Quantity:    0.001

RESPONSE DETAILS:
  Order ID:        12345678
  Status:          FILLED
  Executed Qty:    0.001
  Average Price:   45231.50
  Time:            1708359046123
  Update Time:     1708359046456
============================================================
```

### Failed Order

```
============================================================
✗ ORDER PLACEMENT FAILED
============================================================

REQUEST DETAILS:
  Symbol:      BTCUSDT
  Side:        BUY
  Order Type:  LIMIT
  Quantity:    0.001
  Price:       10000

ERROR: API Error (4014): Order price too low
============================================================
```

## Error Handling

The bot handles various error scenarios:

### Validation Errors
- Invalid symbol format
- Invalid side (must be BUY or SELL)
- Invalid order type (must be MARKET or LIMIT)
- Invalid quantity (must be positive number)
- Missing price for LIMIT orders

### API Errors
- Authentication failures (invalid API key/secret)
- Insufficient balance
- Invalid order parameters
- Network timeouts
- Connection errors

All errors are logged and displayed with clear messages.

## Architecture

### `client.py` - Binance API Wrapper
- Direct REST API calls (no external SDK dependencies)
- Request signing with HMAC-SHA256
- Automatic timestamp handling
- Error handling and logging
- Timeout protection

### `orders.py` - Order Management
- Validation integration
- Order placement coordination
- Response formatting
- Success/failure handling

### `validators.py` - Input Validation
- Symbol format validation
- Side validation (BUY/SELL)
- Order type validation (MARKET/LIMIT)
- Quantity validation (positive decimal)
- Price validation (positive decimal)
- Comprehensive validation method

### `logging_config.py` - Logging Setup
- Dual output (file + console)
- Automatic log directory creation
- Formatted timestamps and messages

### `cli.py` - Command-Line Interface
- argparse-based argument parsing
- User-friendly error messages
- Exit codes for scripting (0 = success, 1 = failure)

## Testnet Setup

1. Create a Binance testnet account: https://testnet.binancefuture.com
2. Fund your testnet account with USDT (testnet has free funds)
3. Get your API keys from: https://testnet.binancefuture.com/en/usercenter/apps
4. Set API keys as environment variables
5. Start trading!

**Note**: Testnet is completely separate from mainnet. Any orders placed here do not affect real funds.

## Best Practices

1. **Always use testnet first** to verify your orders work
2. **Start with small quantities** to test the system
3. **Check logs** when something goes wrong
4. **Validate your prices** before placing LIMIT orders
5. **Use MARKET orders** if you want immediate execution
6. **Use LIMIT orders** for more control over entry/exit

## Extending the Bot

The architecture supports easy extensions:

```python
# Use the components directly
from bot import BinanceClient, OrderManager

client = BinanceClient()
manager = OrderManager(client)

# Place order programmatically
result = manager.place_order(
    symbol="BTCUSDT",
    side="BUY",
    order_type="MARKET",
    quantity="0.001"
)
```

## Troubleshooting

### "Missing Binance API credentials"
- Set `BINANCE_API_KEY` and `BINANCE_API_SECRET` environment variables
- Verify the keys are correct on testnet.binancefuture.com

### "Order price too low/high"
- Check the symbol's price limits on Binance
- Use the order book to verify reasonable prices

### "Connection timeout"
- Check your internet connection
- Verify testnet.binancefuture.com is accessible
- Try again after a few seconds

### "Invalid quantity"
- Some symbols have minimum order sizes
- Check Binance's trading rules for the symbol
- Increase quantity if needed

## License

MIT License - Feel free to use and modify for your needs

## Support

For Binance Futures Testnet support: https://testnet.binancefuture.com/
For API documentation: https://binance-docs.github.io/apidocs/futures/
