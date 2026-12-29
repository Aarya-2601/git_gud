choice = 'y'

while choice in ('y', 'Y'): # make 'Y' valid too
    try:
        # typecast the below 2 to a list
        numbers = [float(x) for x in input("Enter the input numbers separated by spaces: ").split()]
        operators = input("Enter operators between them (space-separated): ").split()

        # check length matching
        if len(numbers) - 1 != len(operators): # off-by-one check: N numbers need N-1 operators
            print("Enter one fewer operator than the number of inputs.")
            continue

        result = numbers[0]
        invalid_op = False

        for i, op in enumerate(operators):
            b = numbers[i + 1]
            # correct the ops
            match op:
                case '+':
                    result += b
                case '-':
                    result -= b
                case '*':
                    result *= b
                case '/':
                    result /= b
                case '%':
                    result %= b
                case '//':
                    result //= b
                case '**':
                    result **= b
                case _:
                    invalid_op = True
                    print("Invalid ops vro")
                    break

        if invalid_op:
            continue

        print(f"Output: {result}")
    except Exception as e:
        print(f"Exception: {e}")
    finally:
        choice = input("Do you want to continue? [y/n] : ") # always ask before ending

# Shorter version using eval() (handles brackets & precedence; only use on trusted input):
expr = input("Enter arithmetic expression: ")
print("Output:", eval(expr, {"__builtins__": {}}))