# 🎙️ Meeting Summarizer AI

An AI-powered web app that **transcribes**, **summarizes**, and **extracts actionable insights** from meeting recordings — directly from a **YouTube video link**.

Built with **Streamlit**, this app simplifies post-meeting workflows by generating structured notes and key takeaways automatically.

---

<h2>🎥 Demo Preview</h2>

<p align="center">
  <a href="https://www.youtube.com/watch?v=3WrZMzqpFTc" target="_blank">
    <img src="https://img.youtube.com/vi/3WrZMzqpFTc/hqdefault.jpg" 
         alt="Meeting Summarizer Demo" 
         width="800"
         style="border-radius: 8px; cursor: pointer;">
  </a>
</p>

<p align="center">
  🎯 <em>Watch how the app converts a YouTube meeting into a transcript, summary, and actionable insights — all in one click!</em><br>
  ▶️ <strong><a href="https://www.youtube.com/watch?v=3WrZMzqpFTc" target="_blank">Watch Full Demo on YouTube</a></strong>
</p>


---

## 🚀 Features

* 🎧 **Audio Extraction** — Downloads and converts YouTube meetings to processable audio format
* ✍️ **Automatic Transcription** — Converts speech to text using advanced transcription models
* 🧠 **Summarization** — Generates concise summaries of lengthy discussions
* ✅ **Actionable Insights** — Identifies key decisions, follow-ups, and action items
* ⚡ **Caching Support** — Reuse previously processed outputs without re-downloading
* 🧹 **Auto Cleanup** — Removes temporary files after processing

---

## 🧩 Tech Stack

| Component                        | Description                                    |
| -------------------------------- | ---------------------------------------------- |
| **Python 3.9+**                  | Core language                                  |
| **Streamlit**                    | Interactive web UI                             |
| **yt-dlp / ffmpeg**              | YouTube video and audio processing             |
| **Whisper / Speech-to-Text API** | Transcription engine (via `get_transcripts()`) |
| **LLM (e.g., GPT-4)**            | Summarization and insight extraction           |
| **JSON I/O**                     | Structured output storage                      |

---

## 📂 Project Structure

```
📁 meeting-summarizer-ai/
│
├── app.py                         # Streamlit app entry point
├── audio_preprocess.py             # YouTube download & audio conversion logic
├── transcript.py                   # Transcription function
├── summarize_ai.py                 # Summarization logic
├── actionable_insights.py          # Key task/insight extraction
├── final_audio_output.json         # Cached results (auto-generated)
└── requirements.txt                # Python dependencies
```

---

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/meeting-summarizer-ai.git
   cd meeting-summarizer-ai
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate       # Mac/Linux
   venv\Scripts\activate          # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

1. **Run the Streamlit app**

   ```bash
   streamlit run app.py
   ```

2. **Open your browser** at [http://localhost:8501](http://localhost:8501)

3. **Enter a YouTube meeting link**, for example:

   ```
   https://www.youtube.com/watch?v=3WrZMzqpFTc
   ```

4. Click **“🚀 Process Meeting”** to:

   * Extract and preprocess the audio
   * Generate transcript
   * Summarize discussion
   * Display actionable insights

---

## 🧠 Example Workflow

**Input:**

> YouTube link to a 1-hour team meeting recording.

**Process:**

1. Convert YouTube video → Audio (`.webm`)

   ```bash
   yt-dlp -x --audio-format webm -o "meeting_audio.%(ext)s" "https://www.youtube.com/watch?v=3WrZMzqpFTc"
   ```
2. Transcribe speech → Text
3. Summarize → “Project Alpha kickoff discussed; key blockers identified; next sprint deadline agreed.”
4. Extract Actionable Insights →

   * [ ] Alice to finalize design assets by Friday
   * [ ] Bob to sync with QA on test cases
   * [ ] Team to review progress on Monday

---

## 📄 Output Example

A JSON file is generated as `final_audio_output.json`:

```json
{
  "transcript_text": "Full transcript of the meeting...",
  "summarize_response": "The meeting discussed key project milestones...",
  "actionable_insights_response": "- Prepare slides for client meeting\n- Send summary email by EOD"
}
```

---

## 🔁 Cached Mode

You can reuse previously generated results using the **“Use Cached Results”** checkbox.
This prevents re-downloading and re-transcribing audio for the same video.

---

## 🧪 File References

| Function                    | Source                   | Description                                     |
| --------------------------- | ------------------------ | ----------------------------------------------- |
| `get_webm_from_mp4()`       | `audio_preprocess.py`    | Downloads and converts YouTube video to `.webm` |
| `get_transcripts()`         | `transcript.py`          | Converts audio to text                          |
| `get_summarized_output()`   | `summarize_ai.py`        | Generates 3–5 sentence summary                  |
| `get_actionable_insights()` | `actionable_insights.py` | Extracts tasks and follow-ups                   |

---

## 👩‍💻 Author

**G. Siva Kumar**
📧 [gesivak21@example.com](mailto:gesivak21@gmail.com)
🌐 [GitHub](https://github.com/gesivak21/Portfolio)


