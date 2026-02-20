# Setup and configuration guide

## Quick Start (Windows)

```powershell
# 1. Navigate to project
cd trading_bot_project

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate

# 4. Install dependencies
pip install -r trading_bot/requirements.txt

# 5. Set environment variables
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here

# 6. Test the bot
python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001
```

## Quick Start (macOS/Linux)

```bash
# 1. Navigate to project
cd trading_bot_project

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r trading_bot/requirements.txt

# 5. Set environment variables
export BINANCE_API_KEY=your_api_key_here
export BINANCE_API_SECRET=your_api_secret_here

# 6. Test the bot
python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001
```

## Getting Binance API Keys

1. Go to https://testnet.binancefuture.com
2. Sign up for a testnet account
3. Go to User Center → API Management
4. Create a new API key
5. Save your API Key and Secret Key

**Important**: 
- Keep your API keys SECRET
- Only use testnet keys for this project
- Never commit `.env` to version control

## Testing Commands

```bash
# Market buy order (immediate execution)
python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001

# Limit buy order (with price)
python -m bot.cli -s BTCUSDT -si BUY -t LIMIT -q 0.001 -p 45000

# Market sell order
python -m bot.cli -s ETHUSDT -si SELL -t MARKET -q 1.0

# Limit sell order
python -m bot.cli -s ETHUSDT -si SELL -t LIMIT -q 1.0 -p 2500

# Get help
python -m bot.cli --help
```

## Checking Logs

```bash
# View log file in editor
cat logs/trading_bot.log  # macOS/Linux
type logs\trading_bot.log # Windows

# Real-time log tail
tail -f logs/trading_bot.log  # macOS/Linux
Get-Content logs/trading_bot.log -Wait -Tail 20  # Windows PowerShell
```

## Troubleshooting

### "Command not found"
Make sure virtual environment is activated: `source venv/bin/activate` or `venv\Scripts\activate`

### "API credentials missing"
```bash
export BINANCE_API_KEY=your_key
export BINANCE_API_SECRET=your_secret
```

### "Connection refused"
- Check internet connection
- Verify testnet.binancefuture.com is accessible
- Check firewall settings

### "Order price too low"
- Some pairs have minimum price limits
- Check current price and try a reasonable value
- Use MARKET orders to avoid price issues

## Project Files

- `bot/client.py` - REST API wrapper with signing
- `bot/orders.py` - Order placement logic
- `bot/validators.py` - Input validation
- `bot/logging_config.py` - Logging setup
- `bot/cli.py` - CLI interface
- `requirements.txt` - Python dependencies
- `README.md` - Full documentation

## Next Steps

1. Get testnet API keys
2. Set environment variables
3. Run a test order
4. Check logs for details
5. Integrate into your trading system
