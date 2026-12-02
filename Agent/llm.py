
# This file integrates our large language model (LLM) and connects its API key using Groq, which will interpret user questions (input tokens), reason about the dataset, and eventually decide which tools to call in the Tools folder.
# To set this up, we install (pip install langchain-groq langchain-core)

import os # import os to access environment variables for the API key
from pathlib import Path
from langchain_groq import ChatGroq # import ChatGroq to connect LangChain with Groq Cloud
from dotenv import load_dotenv # import our secret file .env coz of api key

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

def get_llm():  # created get_llm def func
    api_key = os.getenv("GROQ_API_KEY") # fetch the API key from the environment variable GROQ_API_KEY, which is stored in the .env file. This key is essential for authenticating requests to the Groq API.
    if not api_key or not api_key.strip(): # for whitespaces
        raise RuntimeError("GROQ_API_KEY is missing. Set it in the project .env file or environment.")

    llm_model = ChatGroq( # wrapped all these in a var called llm_model
        model="openai/gpt-oss-20b", # brought Groq's GPT-OSS 20B model here
        temperature=0, # temperature=0 reduces randomness, useful for consistent analytical responses.
        api_key=api_key.strip(), # the api key var
        timeout=60, # time out if it reaches 60 seconds
        max_retries=0 # maximum number of retries for API calls
    )

    return llm_model # return llm_model
