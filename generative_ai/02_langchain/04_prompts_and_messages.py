from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic


while True:
    print("Press 1 to select the OpenAI.")
    print("Press 2 to select the Gemenai.")
    print("Press 3 to select the Claude.")
    user_choice = int(input("Enter your AI choice: "))
    if user_choice in [1, 2, 3]:
        break
    print("Please select a model to answer programing related query .\n")


def SelectModel(user_choice):
    if user_choice == 1:
        return ChatOpenAI(model="gpt-4o")
    elif user_choice == 2:
        return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    elif user_choice == 3:
        return ChatAnthropic(model="claude-sonnet-5-5")
    raise Exception("Invalid user choice")


llm = SelectModel(user_choice)

user_prompt = input("Enter your programming query: ")

prompts = [
    ("system", "You are a software developer."), # Prompts can be of type ("system", "ai", "user")
    ("user", user_prompt),
]

response = llm.invoke(prompts)

print(response.content)