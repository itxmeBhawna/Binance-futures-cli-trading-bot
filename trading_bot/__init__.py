"""
Binance Futures Trading Bot
"""

from .bot.client import BinanceClient, BinanceAPIError
from .bot.orders import OrderManager
from .bot.validators import ValidationError

__version__ = "1.0.0"
__all__ = [
    "BinanceClient",
    "BinanceAPIError",
    "OrderManager",
    "ValidationError"
]
