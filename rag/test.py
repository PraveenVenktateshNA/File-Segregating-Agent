from embeddings import create_embeddings

file = open("test.txt", "r")
text = file.read()
embedding = create_embeddings(text)
file.close()

print(type(embedding))
print(len(embedding))
print(embedding[:10])