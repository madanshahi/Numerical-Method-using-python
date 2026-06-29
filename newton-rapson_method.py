import math  # Used ONLY for the log(x) function values


def f(x):
    """
    Our target function: f(x) = x^2 - ln(x) - 1.2
    """
    return x**2 - math.log(x) - 1.2


def df(x):
    """
    The derivative of f(x).
    f'(x) = 2x - 1/x
    """
    return 2 * x - (1 / x)


def newton_raphson(x0, tolerance=0.001, max_iterations=100):
    # Table Header
    print(f"\n{'Iteration':<10}{'x0 (Current)':<15}{'f(x0)':<12}{'f\'(x0)':<12}{'x1 (Next Guess)':<15}")
    print("-" * 65)

    for i in range(1, max_iterations + 1):
        # Step 1: Prevent division by zero if the slope is perfectly flat
        slope = df(x0)
        if slope == 0:
            print("Error: Derivative is zero. The tangent line is flat and will never cross the x-axis.")
            return None

        # Step 2: Apply the Newton-Raphson formula
        x1 = x0 - f(x0) / slope
        f_x1 = f(x1)

        # Print current step details
        print(f"{i:<10}{x0:<15.4f}{f(x0):<12.4f}{slope:<12.4f}{x1:<15.4f}")

        # Step 3: Check if we are close enough to the root
        if abs(f_x1) < tolerance:
            print(f"\nSuccess! Found root at x ≈ {x1:.4f} after {i} iterations.")
            return x1

        # Step 4: Update our guess for the next loop
        x0 = x1

    print("\nReached max iterations.")
    return x0


# --- Run the program ---
# Newton-Raphson only requires ONE starting guess. Let's start at 1.5.
initial_guess = 1.5

root = newton_raphson(initial_guess)