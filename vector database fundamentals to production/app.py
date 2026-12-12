import chromadb

chroma_client = chromadb.Client()

from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

# Create embedding function object
default_ef = DefaultEmbeddingFunction()


collection_name = "test_collection"

collection = chroma_client.get_or_create_collection(collection_name, embedding_function=default_ef)


#define text documents
documents = [
    {
        "id" : "doc1",
        "text" : "Hello, world!",
    },
    {
        "id" : "doc2",
        "text" : "How are you today ?",
    },
    {
        "id": "doc3",
        "text" : "Goodbye, see you later!"
    }
]

for doc in documents:
    collection.upsert(ids=doc["id"], documents=doc["text"])

#define a query text
query_text  = "How are you today ?"

results = collection.query(
    query_texts=[query_text],
    n_results=3,
)

for idx, document in enumerate(results["documents"][0]):
    doc_id = results["ids"][0][idx]
    distance = results["distances"][0][idx]
    print(f" For the query: {query_text}, \n Found similar documents with id: {doc_id} and distances: {distance} \n Document text: {document} \n")


print(results)














# import chromadb

# chroma_client = chromadb.Client()

# collection_name = "test_collection"

# collection = chroma_client.get_or_create_collection(collection_name)


# #define text documents
# documents = [
#     {
#         "id" : "doc1",
#         "text" : "Hello, world!",
#     },
#     {
#         "id" : "doc2",
#         "text" : "How are you today ?",
#     },
#     {
#         "id": "doc3",
#         "text" : "Goodbye, see you later!"
#     }
# ]

# for doc in documents:
#     collection.upsert(ids=doc["id"], documents=doc["text"])

# #define a query text
# query_text  = "How are you today ? "

# results = collection.query(
#     query_texts=[query_text],
#     n_results=3,
# )

# for idx, document in enumerate(results["documents"][0]):
#     doc_id = results["ids"][0][idx]
#     distance = results["distances"][0][idx]
#     print(f" For the query: {query_text}, \n Found similar documents with id: {doc_id} and distances: {distance} \n Document text: {document} \n")


# print(results)