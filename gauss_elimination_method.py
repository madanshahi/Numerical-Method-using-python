def gauss_elimination(A, B):
    """
    Solves Ax = B using Gauss Elimination without pivoting.
    A: 2D list representing coefficients matrix
    B: List representing constant terms
    """
    n = len(B)

    # Step 1: Forward Elimination to form an Upper Triangular Matrix
    for i in range(n):
        if A[i][i] == 0.0:
            print("Error: Zero detected on the diagonal. Matrix requires pivoting.")
            return None

        for j in range(i + 1, n):
            # Calculate the multiplier factor
            factor = A[j][i] / A[i][i]
            
            # Update row j for both matrix A and vector B
            for k in range(i, n):
                A[j][k] -= factor * A[i][k]
            B[j] -= factor * B[i]

    # Step 2: Back Substitution
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        sum_ax = 0.0
        for j in range(i + 1, n):
            sum_ax += A[i][j] * x[j]
        
        x[i] = (B[i] - sum_ax) / A[i][i]

    return x


# --- Run the Program ---
# Solving:
# 3x + 2y - z = 1
# 2x - 2y + 4z = -2
# -x + 0.5y - z = 0
A_matrix = [
    [3.0, 2.0, -1.0], 
    [2.0, -2.0, 4.0], 
    [-1.0, 0.5, -1.0]
]
B_vector = [1.0, -2.0, 0.0]

print("Solving system of equations...")
solution = gauss_elimination(A_matrix, B_vector)
if solution:
    print(f"Solution: x = {solution[0]:.4f}, y = {solution[1]:.4f}, z = {solution[2]:.4f}")