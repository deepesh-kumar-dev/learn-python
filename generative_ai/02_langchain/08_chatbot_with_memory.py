from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

while True:
    print("Press 1 to select the OpenAI.")
    print("Press 2 to select the Gemenai.")
    print("Press 3 to select the Claude.")
    selected_model = int(input("Enter your AI choice: "))
    if selected_model in [1, 2, 3]:
        break
    print("Please select a correct model to chat.\n")

def SelectModel(selected_model: int):
    if selected_model == 1:
        return ChatOpenAI(model="gpt-4o")
    elif selected_model == 2:
        return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    elif selected_model == 3:
        return ChatAnthropic(model="claude-sonnet-5-5")
    raise Exception("Invalid user choice")

llm = SelectModel(selected_model)

output_parser = StrOutputParser();

prompt_template = ChatPromptTemplate.from_messages([
    {
        "role": "system",
        "content": "You are an AI chatbot. You have to answer the user query properly and politely"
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