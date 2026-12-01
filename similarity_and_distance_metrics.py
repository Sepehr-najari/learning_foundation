import numpy as np
a = np.array(list(map(int, input("Enter A vector: ").split())))
b = np.array(list(map(int, input("Enter B Vector: ").split())))

cosine_similarity= 0 
euclidean_distance  = 0
manhattan_distance = 0
dot_product = 0
if len(a) == len(b):

    for i in range(len(a)):
        dot_product += a[i] * b[i]
        euclidean_distance += (a[i] - b[i]) ** 2
        manhattan_distance += abs(a[i] - b[i])
    norm_a = np.sqrt(np.sum(a ** 2))
    norm_b = np.sqrt(np.sum(b ** 2))
    if norm_a != 0 and norm_b != 0:
        cosine_similarity = dot_product / (norm_a * norm_b)
        print("Cosine Similarity:", cosine_similarity)
    else:
        print("Cosine similarity is undefined for zero vectors")

    euclidean_distance = np.sqrt(euclidean_distance)

    print("Euclidean Distance:", euclidean_distance)
    print("Manhattan Distance:", manhattan_distance)
    
else:
    print("len a and b are diffrent")
