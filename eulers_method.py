def dy_dx(x, y):
    """
    The differential equation: dy/dx = x + y
    """
    return x + y


def euler_method(x0, y0, x_target, h):
    """
    x0, y0: Initial conditions
    x_target: Target x value to solve for
    h: Step size
    """
    x = x0
    y = y0
    steps = int((x_target - x0) / h)

    print(f"\n{'Step':<10}{'x':<10}{'y':<12}{'Slope (dy/dx)':<15}")
    print("-" * 47)
    print(f"{0:<10}{x:<10.2f}{y:<12.5f}{dy_dx(x, y):<15.5f}")

    for i in range(1, steps + 1):
        # Calculate next y value based on current slope
        y = y + h * dy_dx(x, y)
        x = x + h  # Advance x
        
        print(f"{i:<10}{x:<10.2f}{y:<12.5f}{dy_dx(x, y):<15.5f}")

    return y


# --- Run the Program ---
# Given initial condition: y(0) = 1. Let's find y at target x = 1.0 using step size 0.2
init_x = 0.0
init_y = 1.0
target = 1.0
step = 0.2

print("Running Euler's Method:")
final_y = euler_method(init_x, init_y, target, step)
print(f"\nEstimated y at x = {target} is {final_y:.5f}")