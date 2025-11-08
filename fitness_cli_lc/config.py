import os
from dotenv import load_dotenv

load_dotenv()

def get_api_key_groq() -> str:
    key = os.getenv("GROQ_API_KEY")

    #check api key tersedia
    if not key:
        raise RuntimeError("GROQ_API_KEY belum tersedia")
    else:
        print("API key tersedia")
    return key

def get_model() -> str:
    return os.getenv("DEFAULT_GROQ_MODEL")
