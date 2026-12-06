import numpy as np

a = input("Enter something: ")
document = np.array(a.lower().split())

total_words = len(document)

unique_words = np.unique(document)

for word in unique_words:
    count = np.count_nonzero(document == word)
    tf = count / total_words

    print(word, "TF:", tf)

documents = [
    "cybersecurity protects networks from attacks",
    "network security detects attacks",
    "music theory and musical composition"
]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(documents)

print(vectorizer.get_feature_names_out())
print(matrix.toarray())