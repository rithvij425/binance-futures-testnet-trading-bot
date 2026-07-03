from bot.logging_config import logger
import argparse
from binance.exceptions import BinanceAPIException

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="Order side (BUY or SELL)"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order Quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required for LIMIT orders"
    )

    args = parser.parse_args()

    try:

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("=" * 40)
        print("ORDER REQUEST")
        print("=" * 40)
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity:g}")

        if price is not None:
            print(f"Price    : {price}")

        print("=" * 40)

        if order_type == "MARKET":
            response = place_market_order(
                symbol,
                side,
                quantity
            )

        elif order_type == "LIMIT":
            response = place_limit_order(
            symbol,
            side,
            quantity,
            price
        )

        print("\n✅ Order placed successfully!\n")

        print("=" * 40)
        print("ORDER RESPONSE")
        print("=" * 40)

        print(f"Order ID       : {response.get('orderId')}")
        print(f"Symbol         : {response.get('symbol')}")
        print(f"Side           : {response.get('side')}")
        print(f"Order Type     : {response.get('type')}")
        print(f"Status         : {response.get('status')}")
        print(f"Executed Qty   : {response.get('executedQty')}")

        avg_price = response.get("avgPrice")

        if avg_price:
            print(f"Average Price  : {avg_price}")

        print("=" * 40)

    except ValueError as e:
        logger.error(e)
        print(f"\n❌ {e}")

    except BinanceAPIException as e:
        logger.error(e)
        print(f"\n❌ Binance Error: {e.message}")

    except Exception as e:
        logger.exception(e)
        print(f"\nUnexpected Error: {e}")


if __name__ == "__main__":
    main()
