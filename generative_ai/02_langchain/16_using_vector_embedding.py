from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# Creating object to create embedding using it.
embeddings = HuggingFaceEmbeddings(
    model_name="intfloat/e5-large-v2",
    encode_kwargs={"prompt": "passage: "},
    query_encode_kwargs={"prompt": "query: "},
)

# vector_store will be used to store the created embedding and then search them in it.
vector_store = Chroma(
    collection_name="example_collection",
    embedding_function=embeddings,
    persist_directory="./my_chromadb/16_using_vector_embedding/",  # Where to save data locally, remove if not necessary
)

# Example data
texts = [
    "LangChain is a framework for building applications with language models.",
    "Hugging Face hosts thousands of open-source machine learning models.",
    "Chroma is an open-source vector database for storing embeddings locally.",
]

# Generating vector embedding of the data.
doc_vectors = embeddings.embed_documents(texts)

# Gemerated embeding details
print("Embeddings details:")
print("-------------------")
print(f"Embedded {len(doc_vectors)} texts.")
print(f"Vector dimension of each embedding is: {len(doc_vectors[0])}")  # 1024 for e5-large-v2
print(f"First 5 numbers of text 1 embedding is: {doc_vectors[0][:5]}")

# Storing the generated embeddings in the vector database (chromadb) 
vector_store.add_texts(
    texts=texts,
    metadatas=[{"source": "doc1"}, {"source": "doc2"}, {"source": "doc3"}],  # Optional
    ids=["id1", "id2", "id3"],  # Optional: prevents duplicates if you re-run the script
)



# Finding the most similar embeddings in the vector database based on the query.
results = vector_store.similarity_search("What is Chroma?", k=1)

print("\nMost similar embedding data is: ")
print("--------------------------------")
print(results[0].page_content)
print(results[0].metadata)