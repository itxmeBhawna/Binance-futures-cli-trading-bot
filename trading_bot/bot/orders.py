"""
Order placement logic and formatting
"""

from decimal import Decimal
from typing import Dict, Any

from .client import BinanceClient, BinanceAPIError
from .validators import validate_order_params, ValidationError
from .logging_config import logger


class OrderManager:
    """
    Manages order placement and formatting
    
    Validates input, interacts with API, and formats responses
    """
    
    def __init__(self, client: BinanceClient):
        """
        Initialize order manager.
        
        Args:
            client: BinanceClient instance
        """
        self.client = client
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: str = None
    ) -> Dict[str, Any]:
        """
        Place an order with validation.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
            
        Returns:
            Order response
            
        Raises:
            ValidationError: On validation errors
            BinanceAPIError: On API errors
        """
        # Validate inputs
        try:
            validated_symbol, validated_side, validated_order_type, \
                validated_quantity, validated_price = validate_order_params(
                    symbol, side, order_type, quantity, price
                )
        except ValidationError as e:
            logger.error(f"Validation error: {str(e)}")
            raise
        
        # Place order
        try:
            response = self.client.place_order(
                symbol=validated_symbol,
                side=validated_side,
                order_type=validated_order_type,
                quantity=str(validated_quantity),
                price=str(validated_price) if validated_order_type == "LIMIT" else None
            )
            
            return {
                "success": True,
                "request": {
                    "symbol": validated_symbol,
                    "side": validated_side,
                    "type": validated_order_type,
                    "quantity": validated_quantity,
                    "price": validated_price if validated_order_type == "LIMIT" else None
                },
                "response": response
            }
        
        except BinanceAPIError as e:
            return {
                "success": False,
                "error": str(e),
                "request": {
                    "symbol": validated_symbol,
                    "side": validated_side,
                    "type": validated_order_type,
                    "quantity": validated_quantity,
                    "price": validated_price if validated_order_type == "LIMIT" else None
                }
            }
    
    @staticmethod
    def format_order_output(result: Dict[str, Any]) -> str:
        """
        Format order result for console output.
        
        Args:
            result: Order placement result
            
        Returns:
            Formatted string for display
        """
        output = []
        output.append("\n" + "=" * 60)
        
        if result["success"]:
            output.append("✓ ORDER PLACED SUCCESSFULLY")
            output.append("=" * 60)
            
            # Request summary
            request = result["request"]
            output.append("\nREQUEST SUMMARY:")
            output.append(f"  Symbol:      {request['symbol']}")
            output.append(f"  Side:        {request['side']}")
            output.append(f"  Order Type:  {request['type']}")
            output.append(f"  Quantity:    {request['quantity']}")
            if request["price"]:
                output.append(f"  Price:       {request['price']}")
            
            # Response details
            response = result["response"]
            output.append("\nRESPONSE DETAILS:")
            output.append(f"  Order ID:        {response.get('orderId', 'N/A')}")
            output.append(f"  Status:          {response.get('status', 'N/A')}")
            output.append(f"  Executed Qty:    {response.get('executedQty', '0')}")
            
            # Show average price if available and trade occurred
            if response.get('executedQty') and float(response.get('executedQty', 0)) > 0:
                output.append(f"  Average Price:   {response.get('avgPrice', 'N/A')}")
            
            output.append(f"  Time:            {response.get('time', 'N/A')}")
            output.append(f"  Update Time:     {response.get('updateTime', 'N/A')}")
        
        else:
            output.append("✗ ORDER PLACEMENT FAILED")
            output.append("=" * 60)
            
            # Request details
            request = result["request"]
            output.append("\nREQUEST DETAILS:")
            output.append(f"  Symbol:      {request['symbol']}")
            output.append(f"  Side:        {request['side']}")
            output.append(f"  Order Type:  {request['type']}")
            output.append(f"  Quantity:    {request['quantity']}")
            if request["price"]:
                output.append(f"  Price:       {request['price']}")
            
            # Error message
            output.append(f"\nERROR: {result['error']}")
        
        output.append("=" * 60 + "\n")
        return "\n".join(output)
