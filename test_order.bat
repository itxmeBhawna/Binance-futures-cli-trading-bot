# Example: Quick test script to verify setup
# Before running: Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables

@echo off
echo ========================================
echo Binance Trading Bot - Quick Test
echo ========================================
echo.

if "%BINANCE_API_KEY%"=="" (
    echo ERROR: BINANCE_API_KEY environment variable not set
    echo Set it with: set BINANCE_API_KEY=your_key_here
    exit /b 1
)

if "%BINANCE_API_SECRET%"=="" (
    echo ERROR: BINANCE_API_SECRET environment variable not set
    echo Set it with: set BINANCE_API_SECRET=your_secret_here
    exit /b 1
)

echo Environment variables set successfully!
echo.
echo Attempting to place a test MARKET buy order...
echo Command: python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001
echo.

python -m bot.cli -s BTCUSDT -si BUY -t MARKET -q 0.001

echo.
echo Check logs/trading_bot.log for details.
echo.
pause
