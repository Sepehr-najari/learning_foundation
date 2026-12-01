import numpy as np
import math

a = np.array(list(map(float, input("Enter A vector: ").split())))

norm = np.linalg.norm(a)

if norm == 0:
    print("Zero vector cannot be normalized.")
else:
    result = []
    result2 = 0

    for i in range(len(a)):
        result.append(a[i] / norm)

    for i in range(len(result)):
        result2 += result[i] ** 2

    normalized_norm = math.sqrt(result2)

    print("Original Norm:", norm)
    print("Normalized Vector:", result)
    print("Sum of Squares:", result2)
    print("Normalized Norm:", normalized_norm)