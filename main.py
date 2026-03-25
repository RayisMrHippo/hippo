import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

def load_system_prompt():
    workspace = Path("workspace")
    soul_file = workspace / "SOUL.md"
    user_file = workspace / "USER.md"
    
    soul_content = soul_file.read_text(encoding="utf-8") if soul_file.exists() else ""
    user_content = user_file.read_text(encoding="utf-8") if user_file.exists() else ""
    
    return f"{soul_content}\n\n{user_content}"

load_dotenv()

def main():
    llm = ChatOpenAI(
        model="gemma3:27b",
        base_url="http://203.71.78.31:8000/v1",
        api_key="sk-12345678",
        temperature=0.0,
    )
    messages = []
    messages.append(SystemMessage(content=load_system_prompt()))
    messages.append(HumanMessage(content="""請自我介紹你"""))

    for chunk in llm.stream(messages):
        print(chunk.content, end="", flush=True)
        
    # Load environment variables from .env file
    

if __name__ == "__main__":
    main()
