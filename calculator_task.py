class UnknownOperationError(Exception):
    """An exception class"""
    pass


def calculate() -> None:
    """Calculating function"""
    print("======= Welcome to the calculator app =======")
    print("Enter a which operation you would like to work with(+, -, /, *)")
    print("In case you want to leave the program enter 'q'")

    while True:
        try:
            line = input("Enter an example like this (2 + 2) with an operation appealing to you: ").strip()
            if line.lower() == "q":
                print("EXITING")
                break

            parts = line.split()

            if len(parts) < 3:
                print("Type in an example like this (number , operation , the second number)")
                continue

            num1_str, operation, num2_str = parts

            num1 = float(num1_str)
            num2 = float(num2_str)

            if operation == "+":
                result = num1 + num2
            elif operation == "-":
                result = num1 - num2
            elif operation == "*":
                result = num1 * num2
            elif operation == "/":
                result = num1 / num2
            else:
                raise UnknownOperationError(f"ERROR: an unknown operation {operation}")

            print(f"Result: {result}")

        except ValueError:
            print("ERROR: please, enter only numbers")
        except ZeroDivisionError:
            print("ERROR: can`t divide by zero")

if __name__ == "__main__":
    calculate()


