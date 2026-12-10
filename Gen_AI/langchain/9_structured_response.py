from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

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

class MyResponseStructure(BaseModel):
    full_name: str = Field(description="Full name of the user.")
    email: str = Field(description="email of the user.")
    age: int = Field(description="Age of the user.")
    gender: str = Field(description="Gender of the user.")
    about: str = Field(description="About of the user.")

structured_llm = llm.with_structured_output(MyResponseStructure)


prompt_template = ChatPromptTemplate.from_messages([
    {
        "role": "system",
        "content": "You are an AI to collect the user information and return it in structured response."
    },
    {
        "role": "user",
        "content": "{user_input}"
    },
])


user_input = input("\nTell me your details like name, email, age, gender to convert it into structured response: ")

chains = prompt_template | structured_llm
structured_response = chains.invoke({"user_input": user_input})

print(structured_response)