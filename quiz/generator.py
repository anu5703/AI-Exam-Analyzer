from quiz.questions import QUIZ_DATA
from quiz.llm_quiz_generator import generate_quiz_llm
from config import NUM_QUESTIONS


def generate_quiz(topic):
    # Try LLM first
    quiz = generate_quiz_llm(topic)

    if quiz:
        return quiz[:NUM_QUESTIONS]

    # Fallback to static
    return QUIZ_DATA.get(topic, [])[:NUM_QUESTIONS]