from ai_engine import ask


def build_prompt(topic, level):
    return (
        f"Explain the topic '{topic}' for a {level} learner.\n"
        "Follow this exact format:\n"
        "1. Explanation: Clear explanation suited to the level.\n"
        "2. Real-world examples: 2 everyday situations where it applies.\n"
        "3. Quiz: Generate exactly 5 multiple-choice questions. "
        "Each question must have 4 options (A, B, C, D).\n"
        "4. Answer Key: List the correct option for all 5 questions at the end.\n"
        "5. Summary: Cover the main points in 2 or 3 sentences."
    )


def run():
    role = "You are a clear, helpful teacher who gives accurate examples and quizzes."
    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    print("--- Topic Explainer ---")
    print("Type 'exit' as the topic to quit.\n")

    while True:
        topic = input("Enter topic (or 'exit'): ").strip()

        if not topic:
            continue

        if topic.lower() == "exit":
            print("Session ended. Goodbye!")
            break

        level_choice = input("Choose level (1 Beginner, 2 Intermediate, 3 Advanced): ").strip()
        level = levels.get(level_choice, "Beginner")

        temp = {
            "Beginner": 0.3,
            "Intermediate": 0.5,
            "Advanced": 0.7
        }[level]

        prompt = build_prompt(topic, level)

        print(f"\n--- {topic} | {level} | Temp: {temp} ---")
        answer = ask(role, prompt, temperature=temp)
        if answer is None:
            print("Session stopped. Please restart to begin a new chat.")
            break

        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    run()