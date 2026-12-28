"""
Instead of using division as in the implementation of the Euclidean algorithm (within the same folder),
the original Euclidean algorithm as described in the book "Elements" over 2000 years ago uses subtraction.

How the Euclidean algorithm with subtraction works:
    1. Start with the two initial numbers `a` and `b`.
    2. Find the difference `a - b = c`. The difference shares the same greatest common divisor as `a` and `b`.
    3. Take the two lowest numbers of `a`, `b`, and `c`, and find the difference between them.
    4. Repeat steps 2 and 3 until the difference is 0.
    5. The second last difference calculated is the greatest common divisor.

    
Using subtraction instead of division is not as fast, but both methods use the same mathematical principle:

'The greatest common divisor of numbers `a` and `b`, is also the greatest common divisor of the difference between
`a` and `b`.'

This can be shown in just a few lines. Numbers `a` and `b` have a greatest common divisor `x`, which means that both
`a` and `b` can be factorised like this:


                                            a = k * x
                                            b = l * x


After factorisation, subtracting `b` from `a` gives us a very interesting result:

                                            a - b = (k * x) - (l * x)
                                                  = (k - l) * x

We can see that the greatest common divisor (`x`) of `a` and `b` is also the greatest common divisor of the difference
between `a` and `b`!
This principle is why the Euclidean algorithm works, it is what makes it possible.
"""


def gcd_subtraction(a: int, b: int) -> int:
    while a != b:
        if a > b:
            print(f"{a} - {b} = {a - b}")
            a = a - b
        else:
            print(f"{b} - {a} = {b - a}")
            b = b - a

    return a


if __name__ == '__main__':
    a = 120
    b = 25

    print("The Euclidean algorithm using subtraction:\n")
    print(f"The GCD of {a} and {b} is: {gcd_subtraction(a, b)}")
