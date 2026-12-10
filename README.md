# Python and Generative AI

My Python and Generative AI work: practice programs from the basics up, LangChain examples with OpenAI, Gemini and Claude, and small projects.

## Tech stack

- **Language:** Python 3
- **Generative AI:** LangChain, OpenAI, Google Gemini, Anthropic Claude, tiktoken, Pydantic
- **Other:** SpeechRecognition, PyAudio, Piper TTS, gTTS, threading, multiprocessing

## Repository structure

```
.
├── projects/               Mini projects
│   ├── jarvis_voice_assistant/
│   └── console_games/
├── generative_ai/          LLM and LangChain examples
│   ├── 01_llm_fundamentals/
│   └── 02_langchain/
└── python_basics/          Core Python practice programs
    ├── 01_fundamentals/
    ├── ...
    └── 10_concurrency/
```

## Projects

| Project | Description |
| --- | --- |
| [Jarvis voice assistant](projects/jarvis_voice_assistant) | Listens for the wake word "hey jarvis", runs voice commands and replies with an offline (Piper) or online (gTTS) voice. |
| [Console games](projects/console_games) | Number guessing game and stone paper scissors. |

## Generative AI

See [generative_ai/README.md](generative_ai/README.md) for setup.

| Topic | What it covers |
| --- | --- |
| [LLM fundamentals](generative_ai/01_llm_fundamentals) | Tokenization with tiktoken |
| [LangChain](generative_ai/02_langchain) | Chat models (OpenAI, Gemini, Claude), prompts, prompt templates, chaining (LCEL), chatbot with memory, structured output with Pydantic |

## Python basics

See [python_basics/README.md](python_basics/README.md) for the full list.

| Folder | Topic |
| --- | --- |
| `01_fundamentals` | Print, input, variables and arithmetic |
| `02_conditional_statements` | if / elif / else |
| `03_loops` | for and while loops |
| `04_pattern_programs` | Star patterns |
| `05_string_programs` | String handling |
| `06_functions_and_recursion` | Factorial and Fibonacci, iterative and recursive |
| `07_problem_solving` | String and list exercises |
| `08_interview_questions` | Common interview questions, generators, decorators |
| `09_oop` | Classes, access modifiers, inheritance, MRO, abstract classes, exceptions |
| `10_concurrency` | Multithreading and multiprocessing |

## How to run

```bash
git clone https://github.com/deepesh-kumar-dev/learn-python.git
cd learn-python
python3 python_basics/03_loops/01_print_numbers_from_1_to_100.py
```
