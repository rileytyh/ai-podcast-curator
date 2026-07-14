# AI Podcast Curator

A minimal Streamlit app that summarizes podcast transcripts and extracts five key takeaways using the OpenAI API.

## Requirements

- Python 3.10+
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Setup

1. Clone the repository and enter the project directory.

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   # .venv\Scripts\activate    # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy the example environment file and add your API key:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set your key:

   ```
   OPENAI_API_KEY=sk-...
   ```

## Run

```bash
streamlit run main.py
```

The app opens in your browser. Paste a podcast transcript, click **Summarize**, and view the summary plus five key takeaways.

## Project structure

| File | Purpose |
|------|---------|
| `main.py` | Streamlit UI and OpenAI integration |
| `.env.example` | Template for required environment variables |
| `requirements.txt` | Python dependencies |
