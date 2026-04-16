import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def build_quiz_prompt(topic):
    return f"""
You are an expert educator.

Generate EXACTLY 10 multiple-choice questions on the topic: {topic}.

STRICT RULES:
- Output MUST be valid JSON
- No explanations outside JSON
- Each question must have:
    - question
    - options (4 options)
    - answer (must exactly match one option)
    - topic (subtopic name)
    - difficulty (easy/medium/hard)

Ensure:
- Mix of difficulty levels
- Conceptual and applied questions
- No duplicate questions

OUTPUT FORMAT:

[
  {{
    "question": "...",
    "options": ["A", "B", "C", "D"],
    "answer": "...",
    "topic": "...",
    "difficulty": "easy"
  }}
]
"""


def parse_quiz_response(text):
    try:
        # Extract JSON safely
        start = text.find("[")
        end = text.rfind("]") + 1
        json_str = text[start:end]

        data = json.loads(json_str)

        # Basic validation
        if isinstance(data, list) and len(data) > 0:
            return data

    except Exception as e:
        print("Parsing error:", e)

    return None


def generate_quiz_llm(topic):
    prompt = build_quiz_prompt(topic)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        if response and response.text:
            quiz = parse_quiz_response(response.text)

            if quiz:
                return quiz

    except Exception as e:
        print("LLM Quiz Error:", e)

    return None