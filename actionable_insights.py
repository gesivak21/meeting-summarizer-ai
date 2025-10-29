# === Import the necessary libraries === 
from langchain_groq import ChatGroq
from config import groq_api_key
from langchain_core.prompts import ChatPromptTemplate

# ==== Initialize the ChatGroq model ==== 
model = ChatGroq(model="llama-3.1-8b-instant",
                 groq_api_key=groq_api_key)

# === Prompt template for actionable insights === 
def get_actionable_insights(transcript:str) -> str:
    """
    Returns actionable insights from a meeting transcript.
    Args:
        transcript (str): The full transcript of the meeting.
    Returns:
        str: Actionable insights derived from the transcript.
    """

    actionable_insights_system_template = (
    "You are an AI assistant that extracts actionable insights from meeting transcripts.\n"
    "Your goal is to identify clear next steps, decisions, and tasks in concise bullet points.\n"
    "Avoid vague or generic statements."
    )

    actionable_insights_user_template = (
        "Here is the meeting transcript:\n\n{context}\n\n"
        "List the actionable insights from this meeting as bullet points."
    )


    prompt_template = ChatPromptTemplate([
        ("system", actionable_insights_system_template),
        ("user", actionable_insights_user_template)
    ])
    prompt = prompt_template.invoke({"context": transcript})
    response = model.invoke(prompt)
    response = response.content
    return response