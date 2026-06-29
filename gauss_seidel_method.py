def gauss_seidel(A, B, initial_guess, tolerance=0.001, max_iterations=100):
    """
    Solves Ax = B iteratively using the Gauss-Seidel method.
    """
    n = len(B)
    x = list(initial_guess)  # Copy initial guess array

    print(f"\n{'Iteration':<10}{'x':<12}{'y':<12}{'z':<12}")
    print("-" * 46)

    for it in range(1, max_iterations + 1):
        x_old = list(x)  # Track previous values to check for convergence

        for i in range(n):
            # Isolate x[i]: calculate the sum of all other elements in row i
            sum_ax = 0.0
            for j in range(n):
                if i != j:
                    sum_ax += A[i][j] * x[j]
            
            # Update variable value with the latest computed values immediately
            x[i] = (B[i] - sum_ax) / A[i][i]

        # Display progress
        print(f"{it:<10}{x[0]:<12.4f}{x[1]:<12.4f}{x[2]:<12.4f}")

        # Convergence test: Check if the maximum change is within our tolerance
        if max(abs(x[k] - x_old[k]) for k in range(n)) < tolerance:
            print(f"\nSuccess! Converged after {it} iterations.")
            return x

    print("\nReached max iterations.")
    return x


# --- Run the Program ---
# Solving a diagonally dominant system:
# 4x + y - z = 5
# x + 5y + 2z = -6
# x - 2y + 6z = 10
matrix_A = [
    [4.0, 1.0, -1.0],
    [1.0, 5.0, 2.0],
    [1.0, -2.0, 6.0]
]
vector_B = [5.0, -6.0, 10.0]
guesses = [0.0, 0.0, 0.0]  # Starting guesses for x, y, z

gauss_seidel(matrix_A, vector_B, guesses)