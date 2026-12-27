from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# -------- DATABASE --------
conn = sqlite3.connect("data.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS tasks (task TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS notes (note TEXT)")
conn.commit()

# -------- REQUEST MODEL --------
class Request(BaseModel):
    message: str

# -------- AGENTS --------
def task_agent(msg):
    cursor.execute("INSERT INTO tasks VALUES (?)", (msg,))
    conn.commit()
    return "✅ Task saved"

def notes_agent(msg):
    cursor.execute("INSERT INTO notes VALUES (?)", (msg,))
    conn.commit()
    return "📝 Note saved"

def calendar_agent(msg):
    return "📅 Event scheduled (demo)"

# -------- MAIN AGENT --------
def main_agent(message):
    message = message.lower()

    if "task" in message:
        return task_agent(message)
    elif "note" in message:
        return notes_agent(message)
    elif "schedule" in message or "meeting" in message:
        return calendar_agent(message)
    else:
        return "🤖 I didn’t understand, try task/note/schedule"

# -------- API --------
@app.get("/")
def home():
    return {"message": "AI Multi-Agent Backend Running 🚀"}

@app.post("/chat")
def chat(req: Request):
    response = main_agent(req.message)
    return {"response": response}
