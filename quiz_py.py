questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "What is the largest planet in our solar system?",
        "options": ["Earth", "Jupiter", "Mars", "Saturn"],
        "answer": "Jupiter"
    }
]

def run_quiz(questions):
    score = 0
    name = input("Enter your name: ")
    print(f"Welcome to the quiz, {name}!\n")
    print("Please answer the following questions:\n")
    for q in questions:
        print(q["question"])
        for i, option in enumerate(q["options"], 1):
            print(f"{i}.{option}")
        answer = input("Please enter the number of your answer: ")
        if q["options"][int(answer) - 1] == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {q['answer']}\n")
        print("================================================")
    print(f"{name} final score is: {score}/{len(questions)}")
if __name__ == "__main__":
    run_quiz(questions)
