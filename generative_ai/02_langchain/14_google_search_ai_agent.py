from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
output_parser = StrOutputParser()
search = GoogleSerperAPIWrapper()

agent = create_agent(
    model = llm,
    tools = [search.run]
)

prompt_template = ChatPromptTemplate([
    {
        "role": "system",
        "content": "You are an AI chatbot having to search tools as the capability to search on the google to get the latest/updated data from the google and then answer."
    },
    MessagesPlaceholder(variable_name="chat_history"),
    {
        "role": "user",
        "content": "{user_query}"
    }
])

chat_history = []

chains = prompt_template | agent

while True:
    user_query = input("\n\nUser: ")
    result = chains.invoke({"chat_history": chat_history, "user_query": user_query})
    response = result["messages"][-1].text

    print("AI:", response)

    if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
        break

    chat_history.append({"role": "user", "content": user_query})
    chat_history.append({"role": "ai", "content": response})