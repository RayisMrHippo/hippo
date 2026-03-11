import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage


def main():
    # Load environment variables from .env file
    load_dotenv()

    print("🦛 hippo LLM Assistant")
    print("-" * 20)

    # Simple logic to choose model based on environment variables or defaults
    openai_key = os.getenv("OPENAI_API_KEY")
    prompt = "Hello, tell me a quick hippo fact!"

    try:
        if openai_key and openai_key != "your_openai_api_key_here":
            print("Using OpenAI GPT model...")
            model = ChatOpenAI(model="gpt-4o")
        else:
            print("No OpenAI API key found. Falling back to Ollama (llama3.1)...")
            # Assumes Ollama is running and has llama3.1 pulled
            model = ChatOllama(model="llama3.1")

        messages = [
            SystemMessage(content="You are a helpful assistant specialized in hippos."),
            HumanMessage(content=prompt),
        ]

        response = model.invoke(messages)
        print(f"\nAssistant: {response.content}")

    except Exception as e:
        print(f"\nError: {e}")
        print("\nTip: Make sure you have configured your .env file or have Ollama running.")


if __name__ == "__main__":
    main()
