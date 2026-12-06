
import numpy as np

def get_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))

    matrix = []

    for i in range(rows):
        while True:
            row = list(map(int, input(f"Enter row {i+1}: ").split()))

            if len(row) == cols:
                matrix.append(row)
                break

            print(f"Please enter exactly {cols} numbers!")

    return np.array(matrix)


A = get_matrix("Matrix A")
B = get_matrix("Matrix B")

# Shape
print("Shape A:", A.shape)
print("Shape B:", B.shape)

A_SHAPE = A.shape
B_SHAPE = B.shape

# Addition
if A_SHAPE == B_SHAPE:
    print("Addition:\n", A + B)
else:
    print("Addition is not possible: Shapes must be equal.")

# Element-wise Multiplication
if A_SHAPE == B_SHAPE:
    print("Element-wise Multiplication:\n", A * B)
else:
    print("Element-wise multiplication is not possible: Shapes must be equal.")

# Matrix Multiplication
if A_SHAPE[1] == B_SHAPE[0]:
    print("Matrix Multiplication:\n", A @ B)
else:
    print("Matrix multiplication is not possible: Columns of A must equal rows of B.")

# Transpose
print("Transpose Matrix A:\n", A.T)


# Embedding and Query
X = np.array([
    [1, 2, 3],
    [2, 1, 4],
    [3, 2, 1]
])

q = np.array([1, 2, 3])

result = X @ q

print("Dot Product:", result)
