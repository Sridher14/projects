def generate_questions(exam, topic, level, count=5):
    questions = []
    for i in range(count):
        questions.append({
            "question": f"{exam} {topic} question {i+1} ({level})",
            "answer": "A"
        })
    return questions


def chatbot_answer(question, topic):
    return f"This is a simple AI explanation for {question} under {topic}."


def evaluate(user_answer, correct_answer):
    return user_answer.strip().lower() == correct_answer.strip().lower()
