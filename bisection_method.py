import math  # Used ONLY to compute the log(x) function values


def f(x):
    """
    Our target function: f(x) = x^2 - ln(x) - 1.2
    Note: math.log(x) is the natural logarithm (ln).
    If you need base-10 instead, change it to math.log10(x).
    """
    return x**2 - math.log(x) - 1.2


def bisection_method(a, b, tolerance=0.001, max_iterations=100):
    # Step 1: Check if the interval is valid
    if f(a) * f(b) >= 0:
        print("Error: The function must have different signs at a and b.")
        return None

    # Table Header
    print(
        f"\n{'Iteration':<10}{'a':<12}{'b':<12}{'c (Midpoint)':<15}{'f(c)':<12}"
    )
    print("-" * 65)

    # Step 2: Iteration loop
    for i in range(1, max_iterations + 1):
        c = (a + b) / 2  # Find the midpoint
        f_c = f(c)  # Value of function at midpoint

        # Print the current step
        print(f"{i:<10}{a:<12.4f}{b:<12.4f}{c:<15.4f}{f_c:<12.4f}")

        # Step 3: Check if the answer is accurate enough
        if abs(f_c) < tolerance or (b - a) / 2 < tolerance:
            print(
                f"\nSuccess! Found root at x ≈ {c:.4f} after {i} iterations."
            )
            return c

        # Step 4: Narrow down the interval
        if f(c) * f(a) < 0:
            b = c  # Root is in the left half
        else:
            a = c  # Root is in the right half

    print("\nReached max iterations.")
    return (a + b) / 2


# --- Run the program ---
# Using the starting interval [1.0, 1.5] we found above
initial_a = 1.0
initial_b = 1.5

root = bisection_method(initial_a, initial_b)