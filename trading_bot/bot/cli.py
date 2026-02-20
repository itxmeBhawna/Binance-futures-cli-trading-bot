import argparse
from trading_bot.bot.orders import OrderManager
from trading_bot.bot.client import BinanceClient


def prompt_if_missing(value, text, options=None):
    if value:
        return value

    while True:
        if options:
            print(f"\n{text}")
            for i, opt in enumerate(options, 1):
                print(f"{i}. {opt}")
            choice = input("Select option: ").strip()

            if choice.isdigit() and 1 <= int(choice) <= len(options):
                return options[int(choice) - 1]
        else:
            val = input(f"{text}: ").strip()
            if val:
                return val

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("-s", "--symbol")
    parser.add_argument("-si", "--side")
    parser.add_argument("-t", "--type")
    parser.add_argument("-q", "--quantity", type=float)
    parser.add_argument("-p", "--price", type=float)

    args = parser.parse_args()

    symbol = prompt_if_missing(args.symbol, "Choose trading symbol")
    side = prompt_if_missing(args.side, "Choose side", ["BUY", "SELL"])
    order_type = prompt_if_missing(args.type, "Choose order type", ["MARKET", "LIMIT"])
    quantity = prompt_if_missing(args.quantity, "Enter quantity")

    price = None
    if order_type == "LIMIT":
        price = prompt_if_missing(args.price, "Enter limit price")

    client = BinanceClient()
    manager = OrderManager(client)

    result = manager.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    print(result)


if __name__ == "__main__":
    main()
