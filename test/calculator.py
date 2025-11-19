import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def main():
    print("Simple CLI Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit")
    print("Format: number operator number (e.g., 3 + 5)")

    while True:
        try:
            expr = input("Enter expression: ").strip()
            if expr.lower() == 'quit':
                break

            parts = expr.split()
            if len(parts) != 3:
                print("Invalid expression. Format: number operator number")
                continue

            try:
                a = float(parts[0])
                op = parts[1]
                b = float(parts[2])
            except ValueError:
                print("Invalid numbers. Please enter valid numbers.")
                continue

            if op not in ['+', '-', '*', '/']:
                print("Invalid operator. Use +, -, *, /")
                continue

            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)

            print(f"Result: {result}")

        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    main()
