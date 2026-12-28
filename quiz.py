questions = [
    {
        "question": "What does HTML stand for?",
        "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
        "answer": "Hyper Text Markup Language"
    },
    {
        "question": "Which CSS property centers items horizontally in a flex container?",
        "options": ["align-items", "justify-content", "flex-direction", "text-align"],
        "answer": "justify-content"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".py", ".python", ".pt", ".p"],
        "answer": ".py"
    },
    {
        "question": "Which Git command uploads local commits to GitHub?",
        "options": ["git pull", "git push", "git commit", "git clone"],
        "answer": "git push"
    },
    {
        "question": "What does display: flex do to an element?",
        "options": ["Makes it invisible", "Turns it into a flex container", "Adds a border", "Changes its font"],
        "answer": "Turns it into a flex container"
    }
]

score = 0

for i, q in enumerate(questions, 1):
    print(f"\nQuestion {i}: {q['question']}")
    for j, opt in enumerate(q["options"], 1):
        print(f"  {j}. {opt}")
    choice = input("Your answer (enter number): ").strip()
    try:
        selected = q["options"][int(choice) - 1]
    except (ValueError, IndexError):
        selected = ""
    if selected == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong. Answer: {q['answer']}")

print(f"\nFinal score: {score}/{len(questions)}")