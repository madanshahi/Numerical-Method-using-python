def horners_rule(coefficients, x):
    """
    Evaluates a polynomial at a given x using Horner's Rule.
    coefficients: List of numbers from HIGHEST degree to LOWEST degree.
    Example: [3, 0, -2, 5] represents 3x^3 + 0x^2 - 2x + 5
    """
    # Start with the leading coefficient
    result = coefficients[0]

    print(f"Starting value: {result}")

    # Loop through the remaining coefficients
    for i in range(1, len(coefficients)):
        next_coeff = coefficients[i]
        # Multiply current result by x and add the next coefficient
        result = result * x + next_coeff

        print(f"Step {i}: Multiply by {x} and add {next_coeff} -> Current Result = {result}")

    return result


# --- Run the Program ---
# Evaluate P(x) = 2x^3 - 6x^2 + 2x - 1 at x = 3
# Coefficients are: [2, -6, 2, -1]
poly_coeffs = [2, -6, 2, -1]
target_x = 3

print(f"Evaluating polynomial at x = {target_x}:")
final_ans = horners_rule(poly_coeffs, target_x)
print(f"\nThe value of the polynomial at x = {target_x} is {final_ans}")