from bot.client import get_client

client = get_client()

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_symbol(symbol):
    """
    Validate whether the trading symbol exists.
    """

    if not symbol:
        raise ValueError("Symbol cannot be empty.")

    symbol = symbol.upper()

    exchange_info = client.futures_exchange_info()

    valid_symbols = {
        item["symbol"]
        for item in exchange_info["symbols"]
    }

    if symbol not in valid_symbols:
        raise ValueError(
            f"{symbol} is not a valid Futures symbol."
        )

    return symbol


def validate_side(side):
    """
    Validate BUY or SELL.
    """

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError(
            "Side must be BUY or SELL."
        )

    return side


def validate_order_type(order_type):
    """
    Validate MARKET or LIMIT.
    """

    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            "Order type must be MARKET or LIMIT."
        )

    return order_type


def validate_quantity(quantity):

    try:

        quantity = float(quantity)

    except ValueError:

        raise ValueError(
            "Quantity must be a number."
        )

    if quantity <= 0:

        raise ValueError(
            "Quantity must be greater than zero."
        )

    return quantity

def validate_price(price, order_type):
    """
    Price is required only for LIMIT orders.
    """

    if order_type == "LIMIT":

        if price is None:
            raise ValueError(
                "LIMIT orders require a price."
            )

        price = float(price)

        if price <= 0:
            raise ValueError(
                "Price must be greater than zero."
            )

        return price

    return None
