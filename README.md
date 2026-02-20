# Binance-futures-cli-trading-bot
Python CLI trading bot for Binance Futures Testnet supporting MARKET and LIMIT orders with validation, logging, secure API handling, and modular architecture.

🚀 Features

Place MARKET and LIMIT orders via CLI
Interactive prompts for missing inputs
Input validation & error handling
API request/response logging
Modular clean architecture

⚙️ Setup Instructions

1. Clone repository
   
```bash
git clone https://github.com/itxmeBhawna/Binance-futures-cli-trading-bot.git
cd Binance-futures-cli-trading-bot
```

2. Create virtual environment

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create .env file
   
```bash
BINANCE_API_KEY=your_testnet_key

BINANCE_API_SECRET=your_testnet_secret
```

▶️ How to Run

Interactive mode:
```bash
python -m trading_bot.bot.cli
```

Example (Market order):
```bash
python -m trading_bot.bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001
```

Example (Limit order):
```bash
python -m trading_bot.bot.cli -s BTCUSDT -si BUY -t LIMIT -q 5 -p 5000
```

📁 Project Structure
```bash
trading_bot/
  bot/
    cli.py
    client.py
    orders.py
    validators.py
    logging_config.py
logs/
test_order.bat
test_order.sh
requirements.txt
README.md
```

📌 Assumptions

```bash
Uses Binance Futures Testnet API
API keys must have trading permission
Network connectivity required
```

📊 Logs
```bash

Order requests and errors are stored in the logs/ directory.
```
