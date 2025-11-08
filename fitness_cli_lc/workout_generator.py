from langchain.chains import LLMChain
from langchain_groq import ChatGroq
from .prompt import WORKOUT_TEMPLATE
from .config import *
from .logger import log_message
from typing import Optional

def generate_workout_generator(name:str, level:str, goal:str,duration:str, equipment:str,model_name:Optional[str]=None, api_key:Optional[str]=None):
    api_key = get_api_key_groq()
    model_name = get_model()
    llm = ChatGroq(model_name=model_name, api_key=api_key, temperature=0.5,max_tokens=1000)
    chain = LLMChain(llm=llm, prompt=WORKOUT_TEMPLATE,verbose=True)

    try:
        plan = chain.run({
            "name":name,
            "level":level,
            "goal":goal,
            "duration":duration,
            "equipment":equipment
        })
        log_message("Workout plan genrated via LLM")
        return plan.strip()
    except Exception as e:
        log_message(f"LLm Workout error {e}","error")
        return f"Maaf system workout plan bermasalah : {e}"
