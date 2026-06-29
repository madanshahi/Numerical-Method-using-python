def f(x):
    """
    Function to integrate. Let's integrate f(x) = x^2 from x=0 to x=3.
    The exact mathematical area is (3^3)/3 - 0 = 9.0
    """
    return x**2


def trapezoidal_rule(a, b, n):
    h = (b - a) / n
    # Initial formula setup: h/2 * [f(a) + f(b) + 2 * sum(middle terms)]
    area = f(a) + f(b)
    
    for i in range(1, n):
        area += 2 * f(a + i * h)
        
    return (h / 2) * area


def simpsons_13_rule(a, b, n):
    if n % 2 != 0:
        print("Error: Simpson's 1/3 Rule requires an EVEN number of intervals (n).")
        return None
    
    h = (b - a) / n
    area = f(a) + f(b)
    
    for i in range(1, n):
        if i % 2 == 0:
            area += 2 * f(a + i * h)  # Even indices get multiplied by 2
        else:
            area += 4 * f(a + i * h)  # Odd indices get multiplied by 4
            
    return (h / 3) * area


def simpsons_38_rule(a, b, n):
    if n % 3 != 0:
        print("Error: Simpson's 3/8 Rule requires an interval count (n) divisible by 3.")
        return None
        
    h = (b - a) / n
    area = f(a) + f(b)
    
    for i in range(1, n):
        if i % 3 == 0:
            area += 2 * f(a + i * h)  # Multiples of 3 get multiplied by 2
        else:
            area += 3 * f(a + i * h)  # Rest get multiplied by 3
            
    return (3 * h / 8) * area


# --- Run the Program ---
lower_bound = 0
upper_bound = 3
intervals = 6  # 6 is both even and a multiple of 3, letting us test all rules!

print(f"Integrating f(x) = x^2 from {lower_bound} to {upper_bound} with n={intervals} intervals:")
print(f"  Trapezoidal Rule : {trapezoidal_rule(lower_bound, upper_bound, intervals):.5f}")
print(f"  Simpson's 1/3 Rule: {simpsons_13_rule(lower_bound, upper_bound, intervals):.5f}")
print(f"  Simpson's 3/8 Rule: {simpsons_38_rule(lower_bound, upper_bound, intervals):.5f}")