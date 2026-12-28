"""
The Euclidean Algorithm finds the greatest common divisor (gcd) of two numbers `a` and `b`.
The greatest common divisor is the largest number that divides bot `a` and `b` without leaving
a remainder.

It uses division with remainder. It takes the remainder from the previous step to set up the
calculation in the next step.


How it works:
    1. Start with the two initial numbers a and b.
    2. Do a division with remainder: a = q0 * b + r0
    3. Use the remainder (r0) and the divisor (b) from the last calculation to set up the next 
       calculation:
       b = q1 * r0 + r1
    4. Repeat steps 2 and 3 until the remainder is 0.
    5. The second last remainder calculated is the greatest common divisor.

Note: All numbers used by the Euclidean algorithm are integers.
"""


def gcd_division(a: int, b: int) -> None:
    while b != 0:
        remainder = a % b
        print(f"{a} = {a // b} * {b} + {remainder}")
        a = b
        b = remainder

    return a


if __name__ == '__main__':
    # test values to see the algorithm in action
    a = 120
    b = 25
    print("The Euclidean algorithm using division:\n")
    print(f"The GCD of {a} and {b} is: {gcd_division(a, b)}")
