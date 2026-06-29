def lagrange_interpolation(x_points, y_points, target_x):
    """
    Estimates the y-value for a target_x using Lagrange Interpolation.
    x_points: list of known x coordinates
    y_points: list of known y coordinates
    """
    n = len(x_points)
    interpolated_y = 0.0

    # Apply the Lagrange formula
    for i in range(n):
        # Calculate the Lagrange fundamental polynomial term L_i(x)
        term = 1.0
        for j in range(n):
            if i != j:
                # Multiply terms: (x - x_j) / (x_i - x_j)
                term = term * (target_x - x_points[j]) / (x_points[i] - x_points[j])

        # Add the weighted y-value to our total
        interpolated_y += term * y_points[i]
        print(f"Point {i+1}: Data pair ({x_points[i]}, {y_points[i]}) contributed weight {term:.4f}")

    return interpolated_y


# --- Run the Program ---
# Suppose we know these 3 points on a curve: (1, 3), (2, 8), (4, 10)
# We want to estimate what y would be when x = 3
known_x = [1, 2, 4]
known_y = [3, 8, 10]
find_x = 3

print(f"Interpolating value at x = {find_x}:")
estimated_y = lagrange_interpolation(known_x, known_y, find_x)
print(f"\nThe estimated y-value at x = {find_x} is {estimated_y:.4f}")