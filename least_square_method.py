def least_squares_linear(x_points, y_points):
    """
    Calculates the slope (m) and intercept (c) for the best fit line y = mx + c.
    """
    n = len(x_points)

    # Step 1: Calculate the necessary mathematical sums
    sum_x = sum(x_points)
    sum_y = sum(y_points)

    sum_x_squared = sum(x**2 for x in x_points)
    sum_xy = sum(x * y for x, y in zip(x_points, y_points))

    print("Calculated Totals:")
    print(f"  ΣX = {sum_x}, ΣY = {sum_y}, Σ(X²) = {sum_x_squared}, Σ(XY) = {sum_xy}")

    # Step 2: Use Least Squares formulas to find slope (m) and intercept (c)
    # m = (N*Σ(XY) - ΣX*ΣY) / (N*Σ(X²) - (ΣX)²)
    denominator = n * sum_x_squared - (sum_x**2)

    if denominator == 0:
        print("Error: The x values are completely vertical, cannot fit a line.")
        return None

    m = (n * sum_xy - sum_x * sum_y) / denominator

    # c = (ΣY - m*ΣX) / N
    c = (sum_y - m * sum_x) / n

    return m, c


# --- Run the Program ---
# Imagine a scattering of messy data points: (1, 2), (2, 3), (3, 5), (4, 4), (5, 6)
x_data = [1, 2, 3, 4, 5]
y_data = [2, 3, 5, 4, 6]

print("Computing Best Fit Line Equations:")
slope, intercept = least_squares_linear(x_data, y_data)

print("-" * 45)
print(f"Slope (m)     = {slope:.4f}")
print(f"Intercept (c) = {intercept:.4f}")
print(f"Line Equation is: y = {slope:.4f}x + {intercept:.4f}")