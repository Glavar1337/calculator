
import argparse
import logging

# Настройка журнала ошибок
logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s %(levelname)s: %(message)s"
)


def calculate(num1, num2, operation):
    if operation == "plus":
        return num1 + num2

    elif operation == "minus":
        return num1 - num2

    elif operation == "multiply":
        return num1 * num2

    elif operation == "divide":
        if num2 == 0:
            raise ZeroDivisionError("Division by zero")
        return num1 / num2

    else:
        raise ValueError("Unknown operation")


def main():
    parser = argparse.ArgumentParser(
        description="Console calculator"
    )

    parser.add_argument("num1", type=float)
    parser.add_argument("num2", type=float)

    parser.add_argument(
        "--operation",
        required=True,
        choices=["plus", "minus", "multiply", "divide"]
    )

    parser.add_argument(
        "--precision",
        type=int,
        default=2
    )

    parser.add_argument(
        "--verbose",
        action="store_true"
    )

    args = parser.parse_args()

    try:
        if args.precision < 0:
            raise ValueError("Precision cannot be negative")

        result = calculate(
            args.num1,
            args.num2,
            args.operation
        )

        print("Первое число:", args.num1)
        print("Второе число:", args.num2)
        print("Операция:", args.operation)

        print(
            "Результат:",
            round(result, args.precision)
        )

        if args.verbose:
            print("Calculation completed successfully.")

    except (ValueError, ZeroDivisionError) as error:
        logging.error(
            "%s. Message: Error while performing calculation.",
            error
        )
        print("Error:", error)


if __name__ == "__main__":
    main()
