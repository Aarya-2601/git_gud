# ============================================================
# PYTHON COLLECTIONS: RECURSION
# ============================================================
# In this file, we will learn:
# 1. What recursion is
# 2. Base case and recursive case
# 3. Factorial using recursion
# 4. Recursion vs loops
# 5. Your turn: a small task
# ============================================================


# ------------------------------------------------------------
# 1. WHAT IS RECURSION?
# ------------------------------------------------------------
# Recursion is when a function calls ITSELF.
# Each call works on a smaller value, until it reaches the end.

def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)      # the function calls itself


print("--- Countdown ---")

countdown(5)


# ------------------------------------------------------------
# 2. BASE CASE AND RECURSIVE CASE
# ------------------------------------------------------------
# Every recursive function needs two parts:
#
# Base case:      when to STOP.
# Recursive case: call itself with a SMALLER value.
#
# In countdown(), "n == 0" is the base case.
# Without it, the function would never stop!

def sum_up_to(n):
    if n == 0:                    # base case
        return 0
    return n + sum_up_to(n - 1)   # recursive case


print("\n--- Sum Using Recursion ---")

print("Sum of 1 to 5:", sum_up_to(5))    # 5 + 4 + 3 + 2 + 1 = 15


# ------------------------------------------------------------
# 3. FACTORIAL
# ------------------------------------------------------------
# 5! = 5 x 4 x 3 x 2 x 1 = 120
#
# Notice that 5! is just 5 x 4!
# So factorial(5) = 5 * factorial(4), and so on, down to 1.

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


print("\n--- Factorial ---")

print("factorial(5):", factorial(5))

# How factorial(3) works:
#   factorial(3) = 3 * factorial(2)
#                = 3 * 2 * factorial(1)
#                = 3 * 2 * 1
#                = 6


# ------------------------------------------------------------
# 4. RECURSION VS LOOPS
# ------------------------------------------------------------
# Most recursive functions can also be written with a loop.
# Both give the same answer. Pick whichever is easier to read.

def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


print("\n--- Recursion vs Loop ---")

print("Recursion:", factorial(5))
print("Loop:     ", factorial_loop(5))


# ------------------------------------------------------------
# YOUR TURN: POWER OF A NUMBER
# ------------------------------------------------------------
# Finish power(base, exp) using recursion (no loops, no **).
#
# Hint:
#   2^3 = 2 * 2^2
#   Anything to the power 0 is 1. That is your base case!
#
# Example: base 2 and exponent 3 should print Answer: 8

print("\n--- Your Turn: Power ---")


def power(base, exp):
    # TODO: write the base case, then the recursive case
    pass


base = int(input("Enter the base: "))
exp = int(input("Enter the exponent: "))

print("Answer:", power(base, exp))


# ------------------------------------------------------------
# BONUS CHALLENGE
# ------------------------------------------------------------
# 1. Write a recursive function that prints numbers 1 to n.
# 2. Write a recursive function that reverses a string.
# ============================================================
