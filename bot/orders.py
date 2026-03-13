import logging
from bot.client import get_client

client = get_client()


def place_market_order(symbol, side, quantity):
    try:
        logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Market order failed: {str(e)}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        logging.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Limit order failed: {str(e)}")
        raise