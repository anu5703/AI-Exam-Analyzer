# evaluation/analyzer.py

def get_weak_areas(quiz, user_answers):
    weak_questions = []
    topic_errors = {}
    difficulty_errors = {}

    for i, q in enumerate(quiz):
        if user_answers.get(i) != q["answer"]:

            # Question-level
            weak_questions.append(q["question"])

            # Topic-level
            t = q["topic"]
            topic_errors[t] = topic_errors.get(t, 0) + 1

            # Difficulty-level
            d = q["difficulty"]
            difficulty_errors[d] = difficulty_errors.get(d, 0) + 1

    return {
        "weak_questions": weak_questions,
        "topic_errors": topic_errors,
        "difficulty_errors": difficulty_errors
    }