import math  # Used ONLY to compute the log(x) function values


def f(x):
    """
    Our target function: f(x) = x^2 - ln(x) - 1.2
    """
    return x**2 - math.log(x) - 1.2


def secant_method(x0, x1, tolerance=0.001, max_iterations=100):
    # Table Header
    print(f"\n{'Iteration':<10}{'x0':<12}{'x1':<12}{'x2 (New Guess)':<18}{'f(x2)':<12}")
    print("-" * 65)

    for i in range(1, max_iterations + 1):
        # Step 1: Prevent division by zero if the function values are identical
        if f(x1) - f(x0) == 0:
            print("Error: Division by zero because f(x1) equals f(x0).")
            return None

        # Step 2: Apply the Secant formula to find the next approximation
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        f_x2 = f(x2)

        # Print current step details
        print(f"{i:<10}{x0:<12.4f}{x1:<12.4f}{x2:<18.4f}{f_x2:<12.4f}")

        # Step 3: Check if we are close enough to the root
        if abs(f_x2) < tolerance:
            print(f"\nSuccess! Found root at x ≈ {x2:.4f} after {i} iterations.")
            return x2

        # Step 4: Update points for the next iteration
        x0 = x1
        x1 = x2

    print("\nReached max iterations.")
    return x1


# --- Run the program ---
# Let's use 1.0 and 1.5 as our initial guesses just like before
guess_0 = 1.0
guess_1 = 1.5

root = secant_method(guess_0, guess_1)