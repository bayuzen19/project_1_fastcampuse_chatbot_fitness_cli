from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from .config import *
from .logger import log_message
from typing import Optional

SYSTEM = """
you are the best coach in fitness with have skill communicate.
please using indonesia language and answer the question.
"""

TEMPLATE = PromptTemplate(
    input_variables=["history","input"],
    template = (
        "Sitem " + SYSTEM + "\n"
        "History Conversation: \n{history}\n\n"
        "User: {input}\n"
        "Coach: "
    )
)

class LangchainCoach:
    def __init__(self, model_name: str, api_key:str, temperature:float=0.1, max_tokens:int=1000):
        self.model_name = model_name
        self.api_key    = api_key
        # self.temperature=temperature
        # self.max_tokens=max_tokens

        llm = ChatGroq(model_name=model_name, api_key=api_key, temperature=temperature, max_tokens=max_tokens)
        memory = ConversationBufferMemory(return_messages=True)
        self.chain = ConversationChain(llm=llm, memory=memory, prompt=TEMPLATE)
    
    def reply(self, text:str) ->str:
        try:
            response = self.chain.invoke({"input":text})
            answer = response["response"]
            log_message(f"Answer from Coach (LLM): {answer}")
            return answer
        except Exception as e:
            log_message(f"LLM failed to answer: {e}","error")
            return f"Maaf, terjadi kesalahan pada system."