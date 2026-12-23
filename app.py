from database import store_document, search_document

# Sample documents
documents = [
    "Python is a popular programming language.",
    "Machine learning enables computers to learn from data.",
    "Deep learning uses neural networks.",
    "ChromaDB is a vector database.",
    "RAG combines retrieval systems with language models."
]

# Store documents
for i, doc in enumerate(documents):
    store_document(str(i), doc)

print("Documents stored successfully!")

# Search
query = input("\nEnter your search query: ")

results = search_document(query)

print("\nRelevant Documents:")

for document in results["documents"][0]:
    print("-", document)