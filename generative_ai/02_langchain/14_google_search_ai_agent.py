from dotenv import load_dotenv
load_dotenv()

import os
import requests
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
output_parser = StrOutputParser()


@tool
def google_search(query: str) -> str:
    """Search Google for the latest information on a topic."""
    response = requests.post(
        "https://google.serper.dev/search",
        headers={"X-API-KEY": os.environ["SERPER_API_KEY"]},
        json={"q": query},
        timeout=10,
    )
    response.raise_for_status()
    results = response.json().get("organic", [])
    return "\n\n".join(
        f"{r['title']}\n{r.get('snippet', '')}\n{r['link']}" for r in results
    ) or "No results found."


agent = create_agent(
    model = llm,
    tools = [google_search]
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