#!/bin/bash
# Example: Quick test script to verify setup
# Before running: Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables

echo "========================================"
echo "Binance Trading Bot - Quick Test"
echo "========================================"
echo ""

if [ -z "$BINANCE_API_KEY" ]; then
    echo "ERROR: BINANCE_API_KEY environment variable not set"
    echo "Set it with: export BINANCE_API_KEY=your_key_here"
    exit 1
fi

if [ -z "$BINANCE_API_SECRET" ]; then
    echo "ERROR: BINANCE_API_SECRET environment variable not set"
    echo "Set it with: export BINANCE_API_SECRET=your_secret_here"
    exit 1
fi

echo "Environment variables set successfully!"
echo ""
echo "Attempting to place a test MARKET buy order..."
echo "Command: python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001"
echo ""

python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001

echo ""
echo "Check logs/trading_bot.log for details."
echo ""
