from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


while True:
    print("Press 1 to select the OpenAI.")
    print("Press 2 to select the Gemenai.")
    print("Press 3 to select the Claude.")
    user_choice = int(input("Enter your AI choice: "))
    if user_choice in [1, 2, 3]:
        break
    print("Please select a correct model to translate your message.\n")


def SelectModel(user_choice: int):
    if user_choice == 1:
        return ChatOpenAI(model="gpt-4o")
    elif user_choice == 2:
        return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    elif user_choice == 3:
        return ChatAnthropic(model="claude-sonnet-5-5")
    raise Exception("Invalid user choice")


llm = SelectModel(user_choice)

output_parser = StrOutputParser();


def ResponseUpper(response_string: str):
    return response_string.upper()


user_language = input("\nEnter the language in which you want to translate your message: ")

user_message = input("Enter your message: ")

prompt_template = ChatPromptTemplate.from_messages([
    {
        "role": "system",
        "content": "You are a translater and you have to translate the user query in {language}."
    }, # Prompts can be of type ("system", "ai", "user")
    {
        "role": "user",
        "content": "{message}"
    },
])


chains = prompt_template | llm | output_parser | ResponseUpper

formated_response = chains.invoke({"language": user_language, "message": user_message})

print("\nTranalated message:", formated_response)