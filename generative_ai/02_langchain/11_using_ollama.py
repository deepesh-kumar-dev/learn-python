from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


llm =  OllamaLLM(model="qwen3:4b")

output_parser = StrOutputParser();

prompt_template = ChatPromptTemplate.from_messages([
    {
        "role": "system",
        "content": "You are an AI chatbot. You have to answer the user query quickly in sort, properly and politely."
    },
    MessagesPlaceholder(variable_name="chat_history"),
    {
        "role": "user",
        "content": "{user_query}"
    },
])

chat_history = []

while True:
    user_query = input("\nUser query: ")

    chains = prompt_template | llm | output_parser
    formated_response = chains.invoke({"chat_history": chat_history,"user_query": user_query})
    print("\nAI Response:", formated_response)
    if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
        break
    chat_history.append({"role": "user", "content": user_query})
    chat_history.append({"role": "ai", "content": formated_response})