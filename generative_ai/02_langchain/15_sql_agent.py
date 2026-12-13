from dotenv import load_dotenv
load_dotenv()

import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessageChunk
from langchain_core.tools import tool
from langchain.agents import create_agent

DB_PATH = Path(__file__).with_name("my_sql.db")
HISTORY_LIMIT = 20  # Number of recent messages sent to the model
PROMPT_LIMIT = 4000  # Maximum characters in the prompt the AI writes for itself

BASE_PROMPT = """You are a friendly personal assistant with a permanent SQLite memory.

- You maintain your own prompt, shown below under "Your prompt". Always follow it.
- When the user shares or corrects a lasting preference, fact, goal, decision or a way you should behave, call update_prompt in the same turn, without being asked. Do not call it when nothing lasting changed.
- update_prompt replaces the whole text, so send the complete new version: keep everything still true, merge in the new details, and remove what is outdated or what the user wants forgotten. Keep tasks out of it.
- Add plans and commitments with add_task. Change or complete them with update_task. Never add a task that is already listed.
- Your prompt and open tasks are already given below, so answer from them without using a tool.
- Use sql_tool only for other things, such as older messages or completed tasks. Ask before deleting anything.
- Never invent dates or details, and only say something is saved if the tool confirmed it.
- Skip tools for casual chat. Do not mention SQL unless asked."""

FIRST_RUN_PROMPT = """Empty, you have not written it yet. In your reply, also ask the user's name, what they want help with and how they want you to behave. Then write your prompt from their answers with update_prompt."""


# ---------- Database ----------

def run_sql(query: str, values=()):
    """Run one query and return its rows and the number of changed rows."""
    with closing(sqlite3.connect(DB_PATH)) as connection:
        cursor = connection.execute(query, values)
        rows = cursor.fetchall()
        connection.commit()
        return rows, cursor.rowcount


def create_tables():
    run_sql("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        status TEXT NOT NULL DEFAULT 'Pending',
        priority TEXT,
        created_at TEXT NOT NULL DEFAULT (datetime('now')),
        due_date TEXT,
        completed_at TEXT,
        category TEXT
    )""")
    run_sql("""CREATE TABLE IF NOT EXISTS conversation_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        role TEXT NOT NULL,
        message TEXT NOT NULL
    )""")
    run_sql("""CREATE TABLE IF NOT EXISTS assistant_prompt (
        version INTEGER PRIMARY KEY AUTOINCREMENT,
        prompt TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT (datetime('now'))
    )""")


def log_message(role: str, message: str):
    run_sql(
        "INSERT INTO conversation_log (timestamp, role, message) VALUES (datetime('now'), ?, ?)",
        (role, message),
    )


def load_history():
    rows, _ = run_sql(
        "SELECT role, message FROM conversation_log ORDER BY id DESC LIMIT ?", (HISTORY_LIMIT,)
    )
    return [{"role": role, "content": message} for role, message in reversed(rows)]


def load_prompt() -> str:
    """Return the latest version of the prompt the AI wrote for itself."""
    rows, _ = run_sql("SELECT prompt FROM assistant_prompt ORDER BY version DESC LIMIT 1")
    return rows[0][0] if rows else ""


def build_system_prompt():
    """Combine the fixed rules with the AI's own prompt, open tasks and table structure."""
    tasks, _ = run_sql(
        "SELECT id, title, status, due_date FROM tasks "
        "WHERE status NOT IN ('Completed', 'Cancelled') ORDER BY id"
    )
    tables, _ = run_sql(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    )

    task_text = "\n".join(
        f"- [{task_id}] {title} ({status}, due: {due_date or 'not set'})"
        for task_id, title, status, due_date in tasks
    )
    table_text = "\n".join(" ".join(sql.split()) for (sql,) in tables)

    return "\n\n".join([
        BASE_PROMPT,
        "## Tables (timestamps are in UTC, due_date is in local time)\n" + table_text,
        "## Your prompt\n" + (load_prompt() or FIRST_RUN_PROMPT),
        "## Open tasks\n" + (task_text or "None"),
        "## Current local time\n" + datetime.now().strftime("%A, %Y-%m-%d %H:%M"),
    ])


# ---------- Tools ----------

@tool
def update_prompt(new_prompt: str) -> str:
    """Replace your own prompt with a complete new version. Write it as plain text instructions to yourself: who the user is, what they want and how you should behave."""
    new_prompt = new_prompt.strip()
    if not new_prompt:
        return "Not saved: the prompt is empty."
    if len(new_prompt) > PROMPT_LIMIT:
        return f"Not saved: shorten it to under {PROMPT_LIMIT} characters and try again."
    # Every version is kept, so an earlier one can be restored
    run_sql("INSERT INTO assistant_prompt (prompt) VALUES (?)", (new_prompt,))
    return "Prompt updated."


@tool
def add_task(title: str, due_date: str = "", description: str = "") -> str:
    """Add a task. due_date is local time as YYYY-MM-DD or YYYY-MM-DD HH:MM. Leave it empty if the user gave no date."""
    existing, _ = run_sql(
        "SELECT id FROM tasks WHERE lower(title) = lower(?) AND coalesce(due_date, '') = ? "
        "AND status NOT IN ('Completed', 'Cancelled')",
        (title, due_date),
    )
    if existing:
        return f"Already exists as task {existing[0][0]}. Nothing was added."
    run_sql(
        "INSERT INTO tasks (title, due_date, description) VALUES (?, ?, ?)",
        (title, due_date or None, description or None),
    )
    return f"Added task: {title}"


@tool
def update_task(task_id: int, status: str = "", title: str = "", due_date: str = "") -> str:
    """Update a task by its id. Pass only what changes. status is Pending, In Progress, Completed, Cancelled or Blocked."""
    allowed = ["", "Pending", "In Progress", "Completed", "Cancelled", "Blocked"]
    if status not in allowed:
        return f"Invalid status. Use one of: {allowed[1:]}"
    _, changed = run_sql(
        """UPDATE tasks SET
            completed_at = CASE ? WHEN '' THEN completed_at WHEN 'Completed' THEN datetime('now') END,
            status = coalesce(nullif(?, ''), status),
            title = coalesce(nullif(?, ''), title),
            due_date = coalesce(nullif(?, ''), due_date)
        WHERE id = ?""",
        (status, status, title, due_date, task_id),
    )
    return f"Updated task {task_id}." if changed else f"Task {task_id} was not found."


@tool
def sql_tool(query: str) -> str:
    """Run one SQLite query on the database and return the result."""
    try:
        rows, changed = run_sql(query)
        return f"Rows: {rows}" if changed == -1 else f"Rows affected: {changed}"
    except sqlite3.Error as error:
        return f"SQL error: {error}"


# ---------- Chat ----------

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", reasoning_effort="low")

agent = create_agent(
    model = llm,
    tools = [update_prompt, add_task, update_task, sql_tool]
)


def ask(user_query: str, chat_history: list) -> str:
    """Send the query to the agent, print the answer as it arrives and return it."""
    messages = [
        {"role": "system", "content": build_system_prompt()},
        *chat_history[-HISTORY_LIMIT:],
        {"role": "user", "content": user_query},
    ]
    response = ""
    print("AI: ", end="", flush=True)
    for chunk, _ in agent.stream({"messages": messages}, stream_mode="messages"):
        if isinstance(chunk, AIMessageChunk) and chunk.text:
            response += chunk.text
            print(chunk.text, end="", flush=True)
    print()
    return response


def main():
    create_tables()
    chat_history = load_history()

    while True:
        user_query = input("\nUser: ").strip()
        if not user_query:
            continue

        log_message("user", user_query)
        try:
            response = ask(user_query, chat_history)
        except Exception as error:
            print(f"\nSomething went wrong: {error}")
            continue
        log_message("assistant", response)

        if user_query.lower() in ["bye", "ok bye", "good bye", "quit", "exit"]:
            break

        chat_history.append({"role": "user", "content": user_query})
        chat_history.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()
