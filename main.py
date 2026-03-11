import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

def main():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    response = llm.invoke("Hello, how are you?")
    print(response.content)
    # Load environment variables from .env file
    

    


if __name__ == "__main__":
    main()
