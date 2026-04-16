import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_wrong_questions(quiz, answers):
    wrong = []

    for i, q in enumerate(quiz):
        if answers.get(i) != q["answer"]:
            wrong.append(q["question"])

    return wrong


def build_prompt(score, total, analysis, topic, wrong_questions):
    return f"""
You are a highly precise AI tutor.

A student completed a quiz.

Topic: {topic}
Score: {score}/{total}

Weak Topics:
{analysis['topic_errors']}

Difficulty Issues:
{analysis['difficulty_errors']}

Wrong Questions:
{wrong_questions}

STRICT RULES:
- No vague advice like "revise" or "practice more"
- Mention exact subtopics
- Explain WHY mistakes happened
- Include:
    • WHAT to study
    • WHERE to learn
    • HOW MANY HOURS

---

OUTPUT FORMAT:

### Performance Summary

### Weak Areas Explained

### Study Plan (7 Days)

Day 1:
- Topic:
- Subtopics:
- Resource:
- Time:

Day 2:
...
"""


def fallback_feedback(score, total, analysis, wrong_questions):
    return f"""
### Performance Summary
You scored {score}/{total}.

### Weak Areas
Topics: {list(analysis['topic_errors'].keys())}

### Study Plan (7 Days)

Day 1:
- Topic: Fundamentals
- Resource: YouTube
- Time: 2 hours

Day 2:
- Topic: Weak areas
- Resource: Docs
- Time: 3 hours

Day 3:
- Topic: Practice
- Resource: LeetCode
- Time: 2 hours
"""


def generate_feedback(score, total, analysis, topic, quiz, answers):
    wrong_questions = extract_wrong_questions(quiz, answers)

    prompt = build_prompt(
        score,
        total,
        analysis,
        topic,
        wrong_questions
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )

        if response and response.text:
            return response.text.strip()
        else:
            return fallback_feedback(score, total, analysis, wrong_questions)

    except Exception as e:
        print("Gemini API Error:", e)
        return fallback_feedback(score, total, analysis, wrong_questions)