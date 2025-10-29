# Import the necessary libraries 
from openai import OpenAI
from config import openai_api_key

# Instantiate the OpenAI client
client = OpenAI(api_key=openai_api_key)

# Define the function to generate transcripts from OpenAI
def get_transcripts(output_file_path:str) -> str:
    """
    Returns the transcript of a meeting using OpenAI model.
    Args:
        output_file_path (str): The file path for the output audio in .webm format.
    Returns:
        str: Transcript of the meeting.
    """
    with open(output_file_path, "rb") as f:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",  # or "whisper-1"
            file=f
        )

    transcript_text = transcript.text
    return transcript_text
