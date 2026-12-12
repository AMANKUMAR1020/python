from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

# Create embedding function object
default_ef = DefaultEmbeddingFunction()

name = "Paulo"

# Generate embedding
emb = default_ef([name])

print(emb)



