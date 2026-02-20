"""
Input validation for the trading bot
"""

import re
from typing import Tuple
from decimal import Decimal, InvalidOperation


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol format (e.g., BTCUSDT).
    
    Args:
        symbol: The trading symbol
        
    Returns:
        Validated symbol (uppercase)
        
    Raises:
        ValidationError: If symbol format is invalid
    """
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string")
    
    symbol = symbol.upper().strip()
    
    # Basic format validation: alphanumeric only
    if not re.match(r"^[A-Z0-9]{6,}$", symbol):
        raise ValidationError(
            f"Invalid symbol format: {symbol}. Expected format like BTCUSDT"
        )
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side (BUY or SELL).
    
    Args:
        side: The order side
        
    Returns:
        Validated side (uppercase)
        
    Raises:
        ValidationError: If side is invalid
    """
    if not side or not isinstance(side, str):
        raise ValidationError("Side must be a non-empty string")
    
    side = side.upper().strip()
    
    if side not in ("BUY", "SELL"):
        raise ValidationError(f"Side must be BUY or SELL, got: {side}")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type (MARKET or LIMIT).
    
    Args:
        order_type: The order type
        
    Returns:
        Validated order type (uppercase)
        
    Raises:
        ValidationError: If order type is invalid
    """
    if not order_type or not isinstance(order_type, str):
        raise ValidationError("Order type must be a non-empty string")
    
    order_type = order_type.upper().strip()
    
    if order_type not in ("MARKET", "LIMIT"):
        raise ValidationError(f"Order type must be MARKET or LIMIT, got: {order_type}")
    
    return order_type


def validate_quantity(quantity: str) -> Decimal:
    """
    Validate order quantity (must be positive decimal).
    
    Args:
        quantity: The order quantity
        
    Returns:
        Validated quantity as Decimal
        
    Raises:
        ValidationError: If quantity is invalid
    """
    if not quantity or not isinstance(quantity, str):
        raise ValidationError("Quantity must be a non-empty string")
    
    try:
        qty = Decimal(quantity.strip())
    except InvalidOperation:
        raise ValidationError(f"Quantity must be a valid number, got: {quantity}")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be positive, got: {qty}")
    
    return qty


def validate_price(price: str) -> Decimal:
    """
    Validate order price (must be positive decimal).
    
    Args:
        price: The order price
        
    Returns:
        Validated price as Decimal
        
    Raises:
        ValidationError: If price is invalid
    """
    if not price or not isinstance(price, str):
        raise ValidationError("Price must be a non-empty string")
    
    try:
        p = Decimal(price.strip())
    except InvalidOperation:
        raise ValidationError(f"Price must be a valid number, got: {price}")
    
    if p <= 0:
        raise ValidationError(f"Price must be positive, got: {p}")
    
    return p


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None
) -> Tuple[str, str, str, Decimal, Decimal]:
    """
    Validate all order parameters together.
    
    Args:
        symbol: Trading symbol
        side: Order side (BUY/SELL)
        order_type: Order type (MARKET/LIMIT)
        quantity: Order quantity
        price: Order price (required for LIMIT orders, ignored for MARKET)
        
    Returns:
        Tuple of validated (symbol, side, order_type, quantity, price)
        
    Raises:
        ValidationError: If any parameter is invalid
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    
    if validated_order_type == "LIMIT":
        if not price:
            raise ValidationError("Price is required for LIMIT orders")
        validated_price = validate_price(price)
    else:
        # For MARKET orders, price is not needed but validate if provided
        if price:
            validated_price = validate_price(price)
        else:
            validated_price = Decimal("0")  # Placeholder for MARKET orders
    
    return validated_symbol, validated_side, validated_order_type, validated_quantity, validated_price
