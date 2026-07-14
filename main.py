import json
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = """You are a podcast curator. Given a podcast transcript, produce:
1. A concise summary (2-4 paragraphs).
2. Exactly five key takeaways as short, actionable bullet points.

Respond with valid JSON in this shape:
{
  "summary": "string",
  "takeaways": ["string", "string", "string", "string", "string"]
}"""


def summarize_transcript(transcript: str) -> dict:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": transcript},
        ],
    )
    return json.loads(response.choices[0].message.content)


def main() -> None:
    st.set_page_config(page_title="AI Podcast Curator", page_icon="🎙️")
    st.title("🎙️ AI Podcast Curator")
    st.write("Paste a podcast transcript below and get a summary with key takeaways.")

    if not os.getenv("OPENAI_API_KEY"):
        st.error("Set OPENAI_API_KEY in a `.env` file. See `.env.example` for the format.")
        st.stop()

    transcript = st.text_area(
        "Podcast transcript",
        placeholder="Paste the full transcript here...",
        height=300,
    )

    if st.button("Summarize", type="primary"):
        if not transcript.strip():
            st.warning("Please paste a transcript before summarizing.")
            return

        with st.spinner("Summarizing..."):
            try:
                result = summarize_transcript(transcript)
            except Exception as exc:
                st.error(f"Something went wrong: {exc}")
                return

        st.subheader("Summary")
        st.write(result.get("summary", "No summary returned."))

        st.subheader("Key Takeaways")
        takeaways = result.get("takeaways", [])
        if takeaways:
            for i, takeaway in enumerate(takeaways, start=1):
                st.markdown(f"{i}. {takeaway}")
        else:
            st.write("No takeaways returned.")


if __name__ == "__main__":
    main()
