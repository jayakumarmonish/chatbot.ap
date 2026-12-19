
from assistant import generate_answer

print("=" * 50)
print("       PERSONAL AI MODEL TEST")
print("=" * 50)

questions = [
    "What is my name?",
    "Which college am I studying at?",
    "What is my department?",
    "What are my programming skills?",
    "What projects have I developed?"
]

for question in questions:

    print("\nQuestion:", question)

    answer = generate_answer(question)

    print("Answer:", answer)

    print("-" * 50)
