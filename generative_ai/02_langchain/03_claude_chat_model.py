from dotenv import load_dotenv
load_dotenv()

from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(model="claude-sonnet-5-5")

response = llm.invoke("What is Gen AI? Explain me in sort.")

print(response.content)