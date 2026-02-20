"""
Binance Futures API client wrapper
"""

import os
import hashlib
import hmac
import time
from typing import Dict, Any, Optional
from urllib.parse import urlencode
import requests

from .logging_config import logger


class BinanceAPIError(Exception):
    """Custom exception for Binance API errors"""
    pass


class BinanceClient:
    """
    Wrapper for Binance Futures Testnet API
    
    Uses direct REST API calls for flexibility and minimal dependencies.
    Handles request signing, error handling, and logging.
    """
    
    BASE_URL = "https://testnet.binancefuture.com"

    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        """
        Initialize Binance client.
        
        Args:
            api_key: Binance API key (if None, loads from environment)
            api_secret: Binance API secret (if None, loads from environment)
            
        Raises:
            BinanceAPIError: If API credentials are not provided or found
        """
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            raise BinanceAPIError(
                "Missing Binance API credentials. Set BINANCE_API_KEY and "
                "BINANCE_API_SECRET environment variables."
            )
        
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "BinanceTradingBot/1.0"
        })
        
        logger.info("Binance client initialized")
    
    def _sign_request(self, params: Dict[str, Any]) -> str:
        """
        Sign request parameters for authenication.
        
        Args:
            params: Request parameters
            
        Returns:
            Signed query string with signature
        """
        # Convert params to query string
        query_string = urlencode(params)
        
        # Generate signature
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        
        return f"{query_string}&signature={signature}"
    
    def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False
    ) -> Dict[str, Any]:
        """
        Make API request.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            params: Request parameters
            signed: Whether request needs authentication signature
            
        Returns:
            Response JSON as dictionary
            
        Raises:
            BinanceAPIError: On API errors or network issues
        """
        url = f"{self.BASE_URL}{endpoint}"
        params = params or {}
        
        try:
            # Add timestamp for signed requests
            if signed:
                params["timestamp"] = int(time.time() * 1000)
                signed_params = self._sign_request(params)
                url = f"{url}?{signed_params}"
                headers = {"X-MBX-APIKEY": self.api_key}
            else:
                headers = {}
            
            logger.debug(f"Making {method} request to {url}")
            
            # Make request
            if method.upper() == "GET":
                response = self.session.get(url, headers=headers, timeout=10)
            elif method.upper() == "POST":
                response = self.session.post(url, headers=headers, timeout=10)
            else:
                raise BinanceAPIError(f"Unsupported HTTP method: {method}")
            
            # Log response
            logger.debug(f"Response status: {response.status_code}")
            
            # Check for HTTP errors
            response.raise_for_status()
            
            # Parse JSON response
            data = response.json()
            logger.debug(f"Response data: {data}")
            
            # Check for API errors in response
            if "code" in data and data["code"] != 0:
                error_msg = data.get("msg", "Unknown error")
                raise BinanceAPIError(f"API Error ({data['code']}): {error_msg}")
            
            return data
        
        except requests.exceptions.Timeout:
            error_msg = f"Request timeout for {endpoint}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
        
        except requests.exceptions.ConnectionError as e:
            error_msg = f"Connection error for {endpoint}: {str(e)}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
        
        except requests.exceptions.HTTPError as e:
            error_msg = f"HTTP error for {endpoint}: {response.status_code} - {response.text}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
        
        except ValueError as e:
            error_msg = f"Invalid JSON response: {str(e)}"
            logger.error(error_msg)
            raise BinanceAPIError(error_msg)
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Place a futures order.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity
            price: Price (required for LIMIT orders, ignored for MARKET)
            
        Returns:
            Order response from API containing orderId, status, etc.
            
        Raises:
            BinanceAPIError: On API errors
        """
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": str(quantity)
        }
        
        # Add price for LIMIT orders
        if order_type.upper() == "LIMIT":
            params["timeInForce"] = "GTC"  # Good Till Cancel
            params["price"] = str(price)
        
        logger.info(
            f"Placing {order_type} order: {side} {quantity} {symbol} "
            f"@ {price if order_type.upper() == 'LIMIT' else 'market price'}"
        )
        
        try:
            response = self._request(
                "POST",
                "/fapi/v1/order",
                params=params,
                signed=True
            )
            
            logger.info(f"Order placed successfully: {response.get('orderId')}")
            return response
        
        except BinanceAPIError as e:
            logger.error(f"Failed to place order: {str(e)}")
            raise
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information.
        
        Returns:
            Account data including balances
            
        Raises:
            BinanceAPIError: On API errors
        """
        try:
            response = self._request(
                "GET",
                "/fapi/v2/account",
                signed=True
            )
            logger.info("Account info retrieved")
            return response
        
        except BinanceAPIError as e:
            logger.error(f"Failed to get account info: {str(e)}")
            raise
