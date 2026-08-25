import os

from dotenv import load_dotenv

load_dotenv()

from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

def main():
    print("Hello from langchain-course!")
    print(llm.invoke("Hello, how are you?"))
    print(os.getenv("HUGGINGFACEHUB_API_KEY"))


if __name__ == "__main__":
    main()
