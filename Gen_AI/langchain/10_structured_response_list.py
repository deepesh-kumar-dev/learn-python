from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List

while True:
    print("Press 1 to select the OpenAI.")
    print("Press 2 to select the Gemenai.")
    print("Press 3 to select the Claude.")
    selected_model = int(input("Enter your AI choice: "))
    if selected_model in [1, 2, 3]:
        break
    print("Please select a correct model to find movies.\n")

def SelectModel(selected_model: int):
    if selected_model == 1:
        return ChatOpenAI(model="gpt-4o")
    elif selected_model == 2:
        return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    elif selected_model == 3:
        return ChatAnthropic(model="claude-sonnet-5-5")
    raise Exception("Invalid user choice")

llm = SelectModel(selected_model)

class MovieStructure(BaseModel):
    name: str = Field(description="Name of the movie.")
    year: str = Field(description="Year or movie release.")
    rating: int = Field(description="Rating of the movie out of 5.")
    description: int = Field(description="Movie description.")

class MovieListStructure(BaseModel):
    movies: List[MovieStructure] = Field(description="Movies list.")

structured_llm = llm.with_structured_output(MovieListStructure)


prompt_template = ChatPromptTemplate.from_messages([
    {
        "role": "system",
        "content": "You are an AI chatbot of a movie website provide the list of movies to the use based on his query."
    },
    {
        "role": "user",
        "content": "{user_input}"
    },
])


user_input = input("\nWhich type of movies you need: ")

chains = prompt_template | structured_llm
structured_response = chains.invoke({"user_input": user_input})

print(structured_response)