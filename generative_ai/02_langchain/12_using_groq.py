from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(model="openai/gpt-oss-120b")

output_parser = StrOutputParser()

prompt_template = ChatPromptTemplate([
    {
        "role": "system",
        "content": "You are an AI chat boat which will answer the user response correctly and politely."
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

    chains = prompt_template | llm | output_parser
    ai_response = chains.invoke({"chat_history": chat_history,"user_query": user_query})

    print("AI:", ai_response)

    if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
        break

    chat_history.append({"role": "user", "content": user_query})
    chat_history.append({"role": "ai", "content": ai_response})
