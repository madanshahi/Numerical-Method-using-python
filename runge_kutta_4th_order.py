def dy_dx(x, y):
    """
    The differential equation: dy/dx = x + y
    """
    return x + y


def runge_kutta_4th_order(x0, y0, x_target, h):
    x = x0
    y = y0
    steps = int((x_target - x0) / h)

    print(f"\n{'Step':<10}{'x':<10}{'y':<12}")
    print("-" * 32)
    print(f"{0:<10}{x:<10.2f}{y:<12.5f}")

    for i in range(1, steps + 1):
        # Sample 4 different slopes across the step interval
        k1 = h * dy_dx(x, y)
        k2 = h * dy_dx(x + h / 2, y + k1 / 2)
        k3 = h * dy_dx(x + h / 2, y + k2 / 2)
        k4 = h * dy_dx(x + h, y + k3)

        # Apply the weighted average to calculate next y value
        y = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x = x + h  # Advance x
        
        print(f"{i:<10}{x:<10.2f}{y:<12.5f}")

    return y


# --- Run the Program ---
# Testing with identical setup to Euler to see the accuracy bump: y(0) = 1 to target x = 1.0
init_x = 0.0
init_y = 1.0
target = 1.0
step = 0.2

print("Running Runge-Kutta 4th Order Method:")
final_y_rk4 = runge_kutta_4th_order(init_x, init_y, target, step)
print(f"\nEstimated y at x = {target} using RK4 is {final_y_rk4:.5f}")