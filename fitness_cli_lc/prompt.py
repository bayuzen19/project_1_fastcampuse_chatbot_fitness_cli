from langchain.prompts import PromptTemplate

CHAT_SYSTEM = """
you are a friendly, concise Indonesian fitness coach.
- keep answer short and practical
- answer using Indonesia Language.
- avoid medical claims
- only answer in relevant context thats is fitness. if user ask in relevant context, please answer "I cant answer that, because I only fitness coach"
"""

WORKOUT_TEMPLATE = PromptTemplate(
    input = ["name","level","goal","duration","equipment"],
    template=(
        """
        Buatkan perencanaan latihan fitness yang aman dan ringkas.
        - nama : {name}
        - level : {level}
        - goal : {goal}
        - duration : {duration}
        - equipment : {equipment}

        answer :
        1. Ringkas
        2. Pemanasan (bullet points)
        3. Sesi Utama (bullet points)
        4. Pendingin/finisher (bullet points)
        5. Tips singkat nutrisi dan hidrasi (1 paragraph)
        """
    )
)