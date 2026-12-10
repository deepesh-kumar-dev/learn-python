from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", streaming=True)
response_parser = StrOutputParser()

prompt_template = ChatPromptTemplate([
    {
        "role": "system",
        "content": "You are an AI chatbot. You have to answer the user query properly and politely."
    },
    MessagesPlaceholder(variable_name="chat_history"),
    {
        "role": "user",
        "content": "{user_query}"
    }
])

chat_history = []

while True:
    user_query = input("\nUser: ")
    chains = prompt_template | llm | response_parser

    ai_response = chains.stream({"chat_history": chat_history, "user_query": user_query})

    print("AI: ", end="")
    response = ""
    for chunk in ai_response:
        response = response + chunk
        print(chunk, end="")
    print()

    if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
        break
    
    chat_history.append({"role": "user", "content": user_query})
    chat_history.append({"role": "ai", "content": response})