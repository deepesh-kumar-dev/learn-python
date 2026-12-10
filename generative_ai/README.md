# Generative AI

Examples of working with large language models in Python, using LangChain with OpenAI, Google Gemini and Anthropic Claude.

## 01_llm_fundamentals

| File | Concept |
| --- | --- |
| `01_tokenization_with_tiktoken.py` | Encode text into token IDs and decode them back |

## 02_langchain

| File | Concept |
| --- | --- |
| `01_openai_chat_model.py` | Call an OpenAI chat model |
| `02_gemini_chat_model.py` | Call a Google Gemini chat model |
| `03_claude_chat_model.py` | Call an Anthropic Claude chat model |
| `04_prompts_and_messages.py` | System and user messages, choosing the model at runtime |
| `05_chat_prompt_templates.py` | `ChatPromptTemplate` with input variables (translator) |
| `06_chaining_with_lcel.py` | Prompt, model and output parser chained with `\|` |
| `07_chatbot_without_memory.py` | Chat loop where each question is answered on its own |
| `08_chatbot_with_memory.py` | Chat loop that keeps history with `MessagesPlaceholder` |
| `09_structured_output.py` | Return a Pydantic object with `with_structured_output` |
| `10_structured_output_list.py` | Return a list of Pydantic objects (movie suggestions) |

## Setup

```bash
cd generative_ai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # then add your API keys
```

## Run

```bash
python3 02_langchain/08_chatbot_with_memory.py
```

Only the key for the provider you pick is needed.
