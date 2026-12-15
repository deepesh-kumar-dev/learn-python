from dotenv import load_dotenv
from pathlib import Path
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "dataset" / "17_rag"

# Loading every text file of the dataset folder as a document.
documents = [
    Document(page_content=file.read_text(encoding="utf-8"), metadata={"source": file.name})
    for file in sorted(DATA_DIR.glob("*.txt"))
]

# Splitting the documents into small chunks, so that only the relevant part is sent to the LLM.
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
splitted_docs = splitter.split_documents(documents)

print(f"Loaded {len(documents)} files and created {len(splitted_docs)} chunks.")

# Creating object to create embedding using it.
embeddings = HuggingFaceEmbeddings(
    model_name="intfloat/e5-large-v2",
    encode_kwargs={"prompt": "passage: "},
    query_encode_kwargs={"prompt": "query: "},
)

# vector_store will be used to store the created embedding and then search them in it.
vector_store = Chroma(
    collection_name="company_handbook",
    embedding_function=embeddings,
    persist_directory=str(BASE_DIR / "my_chromadb" / "17_rag"),
)

# Unique id of every chunk, e.g. "02_leave_policy.txt-0", so re-running the script updates the chunks instead of adding duplicates.
ids = []
chunk_number = {}
for doc in splitted_docs:
    source = doc.metadata["source"]
    chunk_number[source] = chunk_number.get(source, -1) + 1
    ids.append(f"{source}-{chunk_number[source]}")

# Generating the embeddings of all the chunks and storing them in the vector database (chromadb).
vector_store.add_documents(documents=splitted_docs, ids=ids)

print(f"Stored {len(ids)} chunks in the vector database.")



def get_context(inputs):
    similar_results = vector_store.similarity_search(inputs["user_query"], k=5)
    context = ""
    for data in similar_results:
        context += data.page_content + "\n\n"
    return {
        "user_query": inputs["user_query"],
        "relavent_context": context,
        "chat_history": inputs["chat_history"],
    }

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

output_parser = StrOutputParser()

prompt_template = ChatPromptTemplate([
    {
        "role": "system",
        "content": """
        You are an RAG based AI chat boat which will answer the user query correctly and politely.
        We will provide the related chunks of data to answer the user quer.
        If you not find the revelant/proper answer just say "Currently I am unable to answer this" instead of generating fake answers or haluicating.
        """
    },
    MessagesPlaceholder(variable_name="chat_history"),
    {
        "role": "user",
        "content": """
        User Query: {user_query}

        
        Context: {relavent_context}
        """
    }
])

chat_history = []

while True:
    user_query = input("\nUser: ")



    chains = get_context | prompt_template | llm | output_parser
    ai_response = chains.invoke({"user_query": user_query, "chat_history": chat_history})

    print("AI:", ai_response)

    if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
        break

    chat_history.append({"role": "user", "content": user_query})
    chat_history.append({"role": "ai", "content": ai_response})
