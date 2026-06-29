def newton_interpolation(x_points, y_points, target_x):
    """
    Estimates the y-value for a target_x using Newton's Divided Difference.
    """
    n = len(x_points)

    # Create a 2D grid/table initialized with zeros to hold divided differences
    # The first column will hold our y_points
    coef_table = [[0.0] * n for _ in range(n)]
    for i in range(n):
        coef_table[i][0] = y_points[i]

    # Calculate the Divided Differences table
    for j in range(1, n):
        for i in range(n - j):
            numerator = coef_table[i + 1][j - 1] - coef_table[i][j - 1]
            denominator = x_points[i + j] - x_points[i]
            coef_table[i][j] = numerator / denominator

    # Display the divided difference coefficients (top row of the table)
    coefficients = [coef_table[0][i] for i in range(n)]
    print(f"Calculated Newton Coefficients: {coefficients}")

    # Evaluate the polynomial at target_x
    # P(x) = a0 + a1(x - x0) + a2(x - x0)(x - x1) + ...
    interpolated_y = coefficients[0]
    x_product = 1.0

    for i in range(1, n):
        # Build the product step: (x - x0)(x - x1)...
        x_product *= target_x - x_points[i - 1]
        # Add next term
        interpolated_y += coefficients[i] * x_product

    return interpolated_y


# --- Run the Program ---
# Using the same data points: (1, 3), (2, 8), (4, 10) to find value at x = 3
known_x = [1, 2, 4]
known_y = [3, 8, 10]
find_x = 3

print(f"Interpolating value at x = {find_x}:")
estimated_y = newton_interpolation(known_x, known_y, find_x)
print(f"\nThe estimated y-value at x = {find_x} is {estimated_y:.4f}")