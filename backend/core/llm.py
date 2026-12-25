import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm():

    llm=ChatOllama(

        model=os.getenv("OLLAMA_MODEL","qwen2.5:3b"),

        base_url=os.getenv("OLLAMA_BASE_URL","http://localhost:11434"),

        num_ctx=int (os.getenv("OLLAMA_NUM_CTX","2048")),

        num_predict=int(os.getenv("OLLAMA_NUM_PREDICT","512")),

        temperature=float(os.getenv("OLLAMA_TEMPERATURE","0.1")),

        keep_alive=os.getenv("OLLAMA_KEEP_ALIVE","2m")
    )

    return llm