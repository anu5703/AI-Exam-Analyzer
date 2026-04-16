# evaluation/scorer.py

def calculate_score(quiz, user_answers):
    score = 0

    for i, q in enumerate(quiz):
        if user_answers.get(i) == q["answer"]:
            score += 1

    return score