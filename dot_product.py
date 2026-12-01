import numpy as np

a = np.array(list(map(float, input("Enter A vector: ").split())))
b = np.array(list(map(float, input("Enter B vector: ").split())))

if a.ndim != 1 or b.ndim != 1:
    print("Both inputs must be 1D vectors")

elif a.shape != b.shape:
    print("Vectors have different shapes")

else:
    result = np.dot(a, b)
    print("Dot Product:", result)