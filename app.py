# Import necessary libraries
import streamlit as st
import os
import time
import json
from audio_preprocess import get_webm_from_mp4
from transcript import get_transcripts
from summarize_ai import get_summarized_output
from actionable_insights import get_actionable_insights

# Function: Download audio, transcribe, summarize
def process_meeting(youtube_url:str, cache:bool=False) -> str:
    try:
        if not cache:
            # Input and output files
            input_file = "meeting_audio.mp4"
            output_file = "meeting_audio.webm"

            # Step 1: Download the youtube file and convert mp4 to webm format
            flag = get_webm_from_mp4(youtube_url=youtube_url, input_file=input_file, output_file=output_file)

            if flag:
                # Step 2: Transcribe the audio file
                transcript_text = get_transcripts(output_file_path=output_file)

                # Step 3: Summarize transcript
                summarize_response = get_summarized_output(transcript=transcript_text)

                # Step 4: Actionable insights from a transcript
                actionable_insights_response = get_actionable_insights(transcript=transcript_text)
                
                # Step 5: Clean up the downloaded audio file
                try:
                    os.remove(output_file)
                except Exception:
                    pass  # ignore cleanup errors

                # Step 6: Save the output in a json file
                try:
                    final_response = {"transcript_text": transcript_text,
                                    "summarize_response": summarize_response,
                                    "actionable_insights_response": actionable_insights_response
                                    }
                    # Save to JSON file
                    with open("final_audio_output.json", "w") as f:
                        json.dump(final_response, f, indent=4)
                        
                except Exception as e:
                    st.warning(f"Error: {e}")
            else:
                st.warning("❌ Download unsuccessful....")
                return None, f"❌ Something went wrong"
        else:
            try:
                st.warning("⚡ Using cached responses")
                with open("final_audio_output.json", "r") as f:
                    final_response = json.load(f)

                # load the cached data    
                transcript_text = final_response["transcript_text"]
                summarize_response = final_response["summarize_response"]
                actionable_insights_response = final_response["actionable_insights_response"]
            except Exception as e:
                st.warning(f"Error:{e}")

        return transcript_text, summarize_response, actionable_insights_response

    except Exception as e:
        return None, f"❌ Something went wrong: {str(e)}"

# ----------------- Streamlit UI -----------------
st.set_page_config(page_title="Meeting Summarizer", page_icon="🎙️", layout="wide")

st.title("🎙️ Meeting Summarizer")
st.markdown(
    """
    Paste a **YouTube meeting link** below and let the AI do the rest:
    - Extract audio
    - Transcribe conversation
    - Generate a **concise summary** (3-5 sentences)
    - Provide **actionable insights** (key tasks and follow-ups)
    """
)

def stream_text(full_text, delay: float = 0.05):
        """Stream tokens safely, then show as markdown at the end."""
        placeholder = st.empty()
        output = ""
        for token in full_text.split():
            output += token + " "
            placeholder.text(output)   # plain text while streaming
            time.sleep(delay)

        placeholder.markdown(full_text)  # final clean markdown render

# Input field
youtube_url = st.text_input("📺 YouTube Link", placeholder="https://www.youtube.com/watch?v=...", key="youtube_url")

# Cache toggle
use_cache = st.checkbox("Use Cached Results", value=False)

# Clear session button
if st.button("🔄 Clear Session"):
    st.session_state.clear()  # Clear all session state variables
    st.session_state["youtube_url"] = ""  # reset the text input specifically
    st.rerun()  # Rerun the app


# Processing the main function for transcripts and summarization
if st.button("🚀 Process Meeting", use_container_width=True):
    if not youtube_url.strip():
        st.warning("Please enter a valid YouTube link.")
    else:
        with st.spinner("Processing meeting... ⏳"):
            transcript, summary, actionable_insights = process_meeting(youtube_url, cache=use_cache)

        if transcript:
            st.success("✅ Processing complete!")

            col1, spacer, col2 = st.columns([4, 0.2, 4])

            with col1:
                st.subheader("📝 Transcript")
                st.text_area("Transcript", transcript, height=400)
            
            with spacer:
                st.write("")
            
            with col2:
                st.subheader("📌 Summary")
                stream_text(summary, delay=0.08)
            
            # st.subheader("🚀 Actionable Insights")
            # Centered header
            st.markdown("<h2 style='text-align: center;'>🚀 Actionable Insights</h2>", unsafe_allow_html=True)
            stream_text(actionable_insights, delay=0.08)

            print("\n\n--- Transcription, Summarization, and Actionable Insights extraction completed successfully ---\n\n")

        else:
            st.error(summary)
